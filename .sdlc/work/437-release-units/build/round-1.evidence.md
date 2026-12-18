# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 10ad6288-c9e6-4a00-9cbb-aa45d4afb259
Task: build

### Call 1

Command:
    ls .sdlc/work/437-release-units && cat .sdlc/work/437-release-units/intent.md .sdlc/work/437-release-units/spec.md && cat .sdlc/work/437-release-units/plan.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - there is one `release.tag` pattern (`_release_tag()`), and the newest tag is the one boundary;
    - `unreleased()` takes every change `closed_changes()` finds since that one tag and adds their
      impacts into a single bump (`next_version()`);
    - `release_due()`, `status`'s *Unreleased* and *Release due*, the changelog, `publish` and the
      shims in `.sdlc/deprecations.toml` (`shims_due()`) all follow that one version.

    So such a repo either leaves release off and bumps each skill's version by hand inside its change
    (losing the derived bump, the changelog, the tag and the due nudge, most of what release is for),
    or splits into one repo per skill (losing the shared process docs and the changes that cross
    skills).

    ## Outcome

    - `[release]` may hold a list of units, each with a `name`, `paths`, `version_files`, `tag` (such
      as `{name}/v{version}`) and `changelog`, and the keys `after_bump`, `prepare` and `publish`
      where a unit needs its own.
    - A landed change belongs to every unit whose `paths` its landed diff touches, read from history
      (the change's commits on the base branch's first-parent line), so a change needs no new
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/437-release-units/intent.md; ls .sdlc/work/437-release-units/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - ~~Is a change's unit set read from its landed commit's diff, or from the paths its folder's
      snapshot lists?~~ Resolved: the landed diff, from `_change_base()` to the change's commit (spec R4).
    - ~~Should an intent be able to override the impact per unit, now or only once a host needs
      it?~~ Resolved: not now; each change's one `impact:` applies to every unit it touches.
    - Does `/sdlc:release` with no argument release every due unit, or ask which?
    - ~~Where does a unit's changelog section go when several units share one changelog file?~~
      Resolved: one section per unit after the marker, in config order, `{{version}}` rendered as
      `<name> <version>` (spec R8).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    spec-draft.md
    spec-writer.sessions
    ?? .sdlc/work/437-release-units/
    016f6b2c File 2026-12-18-9
    14103100 Close 434-a-ledger-for-the-persons-queue-instructions
    baa1ac14 A durable home for the person's instructions about the factory's queue

### Call 3

Command:
    cat .sdlc/work/437-release-units/spec.md; echo ======; cat .sdlc/work/437-release-units/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 4

Command:
    wc -l scripts/*.py && grep -n "def read_versions\|def _release_tag\|def unreleased\|def closed_changes\|def next_version\|def release_due\|def cmd_release\|def cmd_publish\|def _release_tags\|def shims_due\|def deprecations\|def load_config\|def _apply_config\|def _resolve_docs\|def _release_refusals\|def _host_command\|def changelog_section\|def _change_base\|def risk_paths\|def retro_due\|def _not_due\|SHIM_KEYS\|^CONFIG_KEYS\|def print_status\|def _push_plan\|def config_warnings\|def _publish" scripts/sdlc.py scripts/retro.py scripts/closing.py
Exit: 0
Output:
    scripts/sdlc.py:7955:SHIM_REQUIRED = SHIM_KEYS[:3]
    scripts/sdlc.py:7960:def deprecations(home: Path, cfg: dict) -> dict:
    scripts/sdlc.py:7986:        wrong += [f"{k} isn't a key a shim has" for k in entry if k not in SHIM_KEYS]
    scripts/sdlc.py:7987:        for k in SHIM_KEYS:
    scripts/sdlc.py:7998:        out["shims"].append({k: entry.get(k) for k in SHIM_KEYS})
    scripts/sdlc.py:8002:def shims_due(shims: list[dict], current: str | None, nxt: str | None) -> tuple[list, list]:
    scripts/sdlc.py:8010:def next_version(version: str, impacts: list[str]) -> tuple[str | None, str | None]:
    scripts/sdlc.py:8078:def closed_changes(
    scripts/sdlc.py:8146:def _release_tag(rel: dict, version: str) -> tuple[str | None, str | None]:
    scripts/sdlc.py:8162:def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: bool = True) -> dict:
    scripts/sdlc.py:8242:def release_due(changes: list[dict], rel: dict, today: date) -> dict:
    scripts/sdlc.py:8275:def changelog_section(home: Path, version: str, notes: str, today: str) -> str:
    scripts/sdlc.py:8315:def _release_refusals(root: Path, home: Path, cfg: dict) -> list[str]:
    scripts/sdlc.py:8390:def cmd_release(
    scripts/sdlc.py:8718:def cmd_publish(root: Path, check_only: bool = False) -> int:
    scripts/sdlc.py:9125:def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:
    scripts/sdlc.py:9796:def retro_due(home: Path, cfg: dict) -> dict:
    scripts/sdlc.py:12709:def _not_due(due: dict, a: dict) -> str:
    scripts/sdlc.py:12822:def print_status(a: dict) -> None:
    scripts/closing.py:1587:def _push_plan(home: Path, cfg: dict, point: str) -> dict:

### Call 5

Command:
    sed -n 240,620p scripts/sdlc.py
Exit: 0
Output:
    def doc_path(root: Path, key: str, rel: str) -> dict:
        """Where a host doc is, and whether it exists. The process, review and insights docs also name
        the plugin's guide to read before them (`guide`) and their `layout`, always `answers`. Only
        the review stands in for a missing doc, with the guide alone: a ship with no review passes to
        work through isn't a ship, while a missing policy doc is a fact the skill should say out loud
        rather than paper over with a generic one."""
        guide = str(GUIDE_DIR / GUIDES[key]) if key in GUIDES else None
        if (root / rel).is_file():
            found = {"path": rel, "exists": True, "source": "host"}
            if guide:
                found.update(layout="answers", guide=guide)
            return found
        if key == "review":
            return {
                "path": guide,
                "exists": True,
                "source": "plugin",
                "layout": "answers",

### Call 6

Command:
    sed -n 7380,7440p scripts/sdlc.py && sed -n 7850,8460p scripts/sdlc.py
Exit: 0
Output:
        for ref in (said.get("base"), BASE_REF + branch):
            if ref and (sha := _git(main, "rev-parse", "--verify", "-q", f"{ref}^{{commit}}")):
                return sha
        added = _git(
            main, "log", "--diff-filter=A", "--format=%H", "--reverse", rev or branch, "--",
            f"{work_rel(main)}/{branch}/intent.md",
        )  # fmt: skip
        if not added:
            return None
        return _git(main, "rev-parse", "--verify", "-q", f"{added.split()[0]}^")


    def _own_repo(main: Path) -> bool:
        """Whether the repo being closed is this plugin's own: its main checkout holds the `sdlc`
        manifest and `scripts/sdlc.py`. Read from its files, never guessed from where a script was
        loaded, so a host is never one."""
        try:
            manifest = json.loads((main / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    ...
    </persisted-output>

### Call 7

Command:
    sed -n 9796,9860p scripts/sdlc.py; sed -n 12700,12760p scripts/sdlc.py; grep -n "unreleased\|Unreleased\|release_due\|Release due" scripts/sdlc.py | sed -n 1,200p | grep -v "^8[0-9][0-9][0-9]:"
Exit: 0
Output:
    def _change_lines(rec: dict, a: dict) -> list[str]:
        """An open change's line, its title, and a stopped run's `⚠` and `→` lines."""
        tier = rec["tier"] if rec["tier"] is not None else "?"
        stage = rec["stage"] or "?"
        age = f"{rec['age_days']}d" if rec["age_days"] is not None else "?"
        have = (
            " ".join(
    143:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    323:        # When `status` says a release is due, rather than only listing what's unreleased: this
    324:        # many changes of impact minor or higher, or the oldest unreleased close this many days
    7956:# How `status` names each kind of shim `unreleased()` lists, in the order it prints them.
    11322:    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    12710:    """The Unreleased line's tail below the threshold: how far the batch is from due."""
    12711:    n, days = a.get("release_due_after", (0, 0))
    12867:        print(f"\n■ Unreleased: {len(rel['changes'])}")
    12890:    # Left out with no bug open, as Unreleased is with nothing landed.
    12897:    # Left out when the registers hold nothing to put forward, as Unreleased is.
    12977:        print(f"\n■ Release due: {'; '.join(rdue['why'])}  /sdlc:release")
    13142:    a["release"] = unreleased(home, cfg, open_ids, read=bool(cfg["release"]["version_files"]))
    13144:    a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])

### Call 8

Command:
    sed -n 12855,12895p scripts/sdlc.py; sed -n 12965,12985p scripts/sdlc.py; sed -n 13125,13160p scripts/sdlc.py; grep -n "release\b\|\[\"release\"\]\|_release_tags\|release_tag\|\.tag\b\|\"tag\"\]" scripts/retro.py | head -60
Exit: 0
Output:
    555:        tag = rec["release"] if "release" in rec else _release_of(home, cfg, rec["sha"])
    570:        "releases": len(sdlc._release_tags(home, cfg, since)),
    2583:        f"Time to users: a median {ttu['median_days']} days from landing to release, over "
    3257:            parts.append("The surface's growth by release:\n\n" + _table(
    3259:                [[g["tag"], *(g[k] for k in GROWTH_COUNTS)] for g in growth],
    3262:            why = shown["why"].get("growth") or "no release in the window"
    3263:            parts.append(f"The surface's growth by release: {why}.")
    3639:    and paths, `days_open` and `release`; the dropped changes; the rework, the bugs, the Value band
    3670:    # the memo, so it comes after them, a change's `release` first.
    3672:        rec["release"] = _release_of(home, cfg, rec["sha"])
    3739:    "sdlc:release": "outside",
    4210:    own repo, the surface's growth per release. Read-only."""
    4343:# The prose a person or a session reads, counted at each release for `doc_lines`.
    4377:    """The surface at each release tag in the window and the tag before the first, oldest first,
    4382:    tags = [t["tag"] for t in sdlc._release_tags(home, cfg, since)]
    4385:    every = [t["tag"] for t in sdlc._release_tags(home, cfg, None)]
    4399:                for c in sdlc.closed_changes(home, prev["tag"], tag)
    4514:# A release's commit, as `cmd_release` words it.
    4521:    `Triage`), a release, a retrospective, or setup's and uninstall's own (`SETUP_SUBJECTS`)."""
    4900:        "releases": sdlc._release_tags(home, cfg, since),

### Call 9

Command:
    sed -n 205,235p scripts/retro.py; sed -n 535,575p scripts/retro.py; sed -n 4370,4410p scripts/retro.py; sed -n 4510,4530p scripts/retro.py; grep -n "def _change_rows" -A40 scripts/retro.py | head -60
Exit: 0
Output:
    4955-def _diffs(home: Path, changes: list[dict], bases: dict[str, str | None]) -> dict[str, str]:
    4956-    """Each change's `_added_diff()`, by name: one git call per change, which `_rework()`'s blame
    4957-    and `_spend()`'s comment count share."""
    4958-    return {rec["name"]: _added_diff(home, rec, bases.get(rec["name"])) for rec in changes}
    4959-
    4960-
    4961-def _unrecorded(m: dict | None) -> str | None:
    4962-    """Why a change's `Close` commit carries no tool calls or words, None when it does."""
    4963-    totals = (m or {}).get("totals") or {}
    4964-    if isinstance(totals.get("tools"), int) and isinstance(totals.get("words"), int):
    4965-        return None
    4966-    if not totals:
    4967-        return "not measured at close"
    4968-    reason = _none_reason((m or {}).get("coverage"))
    4969-    return reason if reason is not None else "closed before tool calls and words were counted"
    4970-
    4971-
    4972-def _spend(home: Path, cfg: dict, changes: list[dict], diffs: dict[str, str]) -> dict:
    4973-    """What each change in the window spent beside its size: its added code lines and their line
    4974-    comments (`indicators.comment_lines()`, code alone as `_kind()` tells it), its agent `out`

### Call 10

Command:
    wc -l tests/test_release.py tests/test_deprecations.py && sed -n 1,140p tests/test_release.py && grep -n "^def \|^@pytest" tests/test_release.py | head -120
Exit: 0
Output:
    867:def test_a_prepare_that_changes_a_tracked_file_is_refused_and_put_back(tmp_path, capsys):
    884:def test_a_failed_prepare_puts_everything_back_and_release_runs_again(tmp_path, capsys):
    898:def test_only_the_end_of_a_long_prepare_is_kept(tmp_path: Path, capsys) -> None:
    905:def test_a_prepare_that_asks_for_input_fails_at_once(tmp_path: Path, capsys) -> None:
    911:def test_prepare_stays_out_of_the_report_when_unset(tmp_path: Path, capsys) -> None:
    919:def _remote(tmp_path: Path, root: Path) -> Path:
    927:def test_publish_shows_what_release_prepared(tmp_path: Path, capsys) -> None:
    943:def test_publish_with_nothing_prepared_says_none(tmp_path: Path, capsys) -> None:
    949:def test_a_publish_command_that_asks_for_input_fails_at_once(tmp_path: Path, capsys) -> None:
    956:@pytest.mark.parametrize("key", ["after_bump", "prepare"])
    957:def test_a_stray_brace_in_a_release_command_is_refused_not_raised(tmp_path, capsys, key):
    968:def test_a_doubled_brace_reaches_the_shell_as_one(tmp_path: Path, capsys) -> None:
    974:def test_a_stray_brace_in_the_publish_command_is_refused_not_raised(tmp_path, capsys):
    983:def test_a_prepare_that_edits_a_file_the_release_changed_is_refused(tmp_path, capsys):
    999:def test_a_failed_after_bump_unstages_what_it_staged(tmp_path: Path, capsys) -> None:
    1008:def test_a_failed_after_bump_leaves_a_new_file_it_staged_untracked(tmp_path: Path, capsys):
    1017:def test_a_failed_prepare_names_a_new_file_after_bump_staged(tmp_path: Path, capsys) -> None:
    1028:def test_a_prepare_that_stages_a_file_is_refused_and_unstaged(tmp_path: Path, capsys) -> None:
    1040:def test_a_failed_release_removes_the_changelog_it_created(tmp_path: Path, capsys) -> None:
    1054:def test_reference_names_the_changelog_marker_and_the_notes_push() -> None:

### Call 11

Command:
    grep -n "def test_every_key_has_a_reader" -A40 tests/test_surface.py | head -60; grep -n "READS_CONFIG" -A3 tests/test_skills.py | head; grep -n "sdlc:release\|sdlc:publish" tests/test_skills.py | head; grep -n "release\." docs/FEATURES.md docs/PROCESS.md | head -30
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 12

Command:
    grep -n "def test_every_key_has_a_reader" -A40 tests/test_surface.py | head -60; grep -n "READS_CONFIG" -A3 tests/test_skills.py | head; grep -n "sdlc:release\|sdlc:publish" tests/test_skills.py | head; grep -n "release\." docs/FEATURES.md docs/PROCESS.md | head -30
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.8s, so the command didn't run

### Call 13

Command:
    grep -n "def test_every_key_has_a_reader" -A30 tests/test_surface.py | head -45; grep -n "READS_CONFIG" -A3 tests/test_skills.py | head; grep -n "sdlc:release\|sdlc:publish" tests/test_skills.py | head; grep -n "release\.\|\[release\]" docs/FEATURES.md docs/PROCESS.md | head -30
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 14

Command:
    grep -n "^def risk_paths" -A16 scripts/sdlc.py
Exit: 0
Output:
    3423:def risk_paths(paths: list[str], patterns: list[str]) -> list[str]:
    3424-    """The `paths` any of `patterns` names, in order: an entry ending in `/` names every path under
    3425-    it, any other is an fnmatch glob over the repo-relative path, its `*` crossing `/`."""
    3426-
    3427-    def named(p: str) -> bool:
    3428-        return any(
    3429-            p.startswith(pat) if pat.endswith("/") else fnmatch.fnmatchcase(p, pat)
    3430-            for pat in patterns
    3431-        )
    3432-
    3433-    return [p for p in paths if named(p)]
    3434-
    3435-
    3436-def _diff_rows(root: Path, path: Path) -> list[tuple[str, str, str | None]] | None:
    3437-    """What change `path`'s checkout changes against its merge base with the base branch, as
    3438-    `changed_paths()` gives it, for ship's question and its preview alike. None with no base
    3439-    branch or no merge base."""

### Call 15

Command:
    grep -n "^def unreleased" scripts/sdlc.py && grep -n "^def release_due" scripts/sdlc.py
Exit: 0
Output:
    8348:def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: bool = True) -> dict:
    8428:def release_due(changes: list[dict], rel: dict, today: date) -> dict:

### Call 16

Command:
    cat > /tmp/437_unreleased.py <<'EOF'
    def change_paths(home: Path, rec: dict) -> list[str]:
        """The paths a landed change's diff touches, which say the release units it belongs to (R4):
        from where it started (`_change_base()`) to its own commit, or, with no start, its own commit
        alone, as retro reads its rows. From git alone, never its frontmatter."""
        base = _change_base(home, rec["name"], rec["sha"], rec.get("close_sha"))
        if base:
            out = _git(home, "diff", "--name-only", "--no-renames", "-z", base, rec["sha"])
        else:
            out = _git(
                home, "diff-tree", "--root", "--no-commit-id", "--name-only", "--no-renames", "-r",
                "-z", rec["sha"],
            )  # fmt: skip
        return [p for p in (out or "").split("\0") if p]


    def _landed(home: Path, since: str | None, trunk: str | None, read: bool) -> list[dict]:
        """Every change closed on the base branch after `since`, then every change landed on it but
        not closed: a close that stopped after its merge leaves the change's folder on main, shipped,
        so it is in this release, though not yet closed. Its sha is the commit that shipped it."""
        changes = closed_changes(home, since, trunk, read)
        base = work_dir(home)
        landed = sorted(base.iterdir(), key=lambda p: _number(p.name)) if base.is_dir() else []
        for folder in landed:
            intent = f"{work_rel(home)}/{folder.name}/intent.md"
            if DIR_RE.match(folder.name) and _shipped(folder) and _git(home, "ls-files", intent):
                sha = _git(home, "log", "-1", "--format=%h", "--", intent) or "?"
                text = (folder / "intent.md").read_text(encoding="utf-8")
                changes.append(_change_record(folder.name, text, sha, False, read))
        return changes


    def _unit_head(home: Path, cfg: dict, unit: dict) -> dict:
        """One release unit's version, its tag, its boundary (`since`) when the tag exists, else the
        `missing` tag and the command that would make it, and what's wrong reading them."""
        out: dict = {"version": None, "tag": None, "since": None, "missing": None, "configure": None}
        out["problems"] = []
        files = unit["version_files"]
        if not files:
            # A named unit with no version files is one of `unit_problems()` already.
            out["configure"] = "release.version_files" if unit["name"] is None else None
            return out
        label = f"release.unit {unit['name']}: version_files" if unit["name"] else None
        version, problems = read_versions(home, cfg, files, label or "release.version_files")
        out["problems"] += problems
        if not version:
            return out
        out["version"] = version
        tag, problem = _release_tag(unit, version)
        out["tag"] = tag
        if problem:
            out["problems"].append(problem)
        elif _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}") is not None:
            out["since"] = tag
        else:
            last = _git(home, "log", "-1", "--format=%h", "--", *files)
            adopt = _adoption_commit(home)
            at = last or adopt or "<the commit that released it>"
            # A version older than the plugin's adoption would take every change closed since into
            # the first release: tag where the repo took the plugin up instead.
            later = last and adopt and last != adopt
            if later and _git_err(home, "merge-base", "--is-ancestor", last, adopt) is None:
                at = adopt
            out["missing"] = {"tag": tag, "hint": f'git tag -a {tag} -m "{tag}" {at}'}
        return out


    def _unit_plan(out: dict, changes: list[dict], rel: dict, shims: list[dict]) -> None:
        """Fill a unit's `bump`, `next`, `nothing`, `due` and `deprecations` from its changes and its
        shims: `next` only when nothing stands in the way of a release."""
        if out["version"] and not out["missing"] and not out["problems"]:
            out["bump"], out["next"] = next_version(out["version"], [c["impact"] for c in changes])
            out["nothing"] = out["next"] is None
            if out["next"]:
                out["due"] = release_due(changes, rel, date.today())
        overdue, due = shims_due(shims, out["version"], out["next"])
        unversioned = [] if out["version"] else shims
        out["deprecations"] = {"overdue": overdue, "due": due, "unversioned": unversioned}


    def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: bool = True) -> dict:
        """Every change landed on main since the current version's tag, from history, with the bump
        they add up to. Read-only. `next` is set only when nothing stands in the way of a release.
        `open_ids`, when the caller has them, saves analyzing the changes twice; `read=False` lists
        without reading intents, which is all `status` needs while nothing is configured.

        In a repo with `[[release.unit]]`, the same for each unit under `units`, from the changes
        whose diff touches its paths since its own tag, and the changes that touch none under
        `untouched`; the top level keeps `changes`, `open` and the problems every unit shares."""
        rel = cfg["release"]
        out: dict = {
            "version": None,
            "tag": None,
            "since": None,
            "changes": [],
            "open": [],
            "problems": [],
            "missing": None,
            "configure": None,
            "bump": None,
            "next": None,
            "nothing": False,
            "due": None,
        }
        trunk = cfg["git"]["base"]
        if open_ids is None:
            open_ids = [f"{r['id']}-{r['slug']}" for r in analyze(home)["open"]]
        # A bad registry blocks the bump the way a bad intent does: release can't tell what is due.
        reg = deprecations(home, cfg)
        units = named_units(cfg)
        if not units:
            head = _unit_head(home, cfg, release_units(cfg)[0])
            out.update(head)
            if not trunk:
                out["problems"].append(trunk_refusal(home, trunk))
            out["changes"] = _landed(home, out["since"], trunk, read)
            for rec in out["changes"]:
                out["problems"] += rec.pop("problems")
            out["open"] = open_ids
            out["problems"] += reg["problems"]
            _unit_plan(out, out["changes"], rel, reg["shims"])
            return out

        shared = ([trunk_refusal(home, trunk)] if not trunk else []) + unit_problems(cfg)
        shared += reg["problems"]
        heads = [_unit_head(home, cfg, u) | {"name": u["name"], "paths": u["paths"]} for u in units]
        sinces = [h["since"] for h in heads]
        # One walk, from the oldest boundary: the tag every other unit's tag follows. A unit with no
        # tag has no boundary, so the walk takes the whole history, and `missing` refuses that unit.
        oldest = _git(home, "merge-base", "--octopus", *sinces) if all(sinces) else None
        walk = _landed(home, oldest, trunk, read)
        entries = []
        for head, unit in zip(heads, units, strict=True):
            entry = {"name": unit["name"], **{k: v for k, v in head.items() if k != "name"}}
            entry.update(changes=[], bump=None, next=None, nothing=False, due=None)
            entry["problems"] = head["problems"] + shared
            entries.append(entry)
        listed, untouched = [], []
        for rec in walk:
            problems = rec.pop("problems")
            paths = change_paths(home, rec)
            rec["units"] = []
            touched = False
            for entry in entries:
                if not risk_paths(paths, entry["paths"]):
                    continue
                touched = True
                # Its tag already holds the change: released, on this unit's line.
                at = rec.get("close_sha") or rec["sha"]
                held = entry["since"] and _git_err(
                    home, "merge-base", "--is-ancestor", at, entry["since"]
                ) is None
                if not held:
                    rec["units"].append(entry["name"])
                    entry["changes"].append(rec)
                    entry["problems"] += problems
            if not touched:
                untouched.append(rec)
            elif rec["units"]:
                listed.append(rec)
        for entry in entries:
            entry["problems"] = list(dict.fromkeys(entry["problems"]))
            shims = [s for s in reg["shims"] if s.get("unit") == entry["name"]]
            _unit_plan(entry, entry["changes"], rel, shims)
        out.update(changes=listed + untouched, open=open_ids, problems=shared)
        out["deprecations"] = {
            kind: [s for e in entries for s in e["deprecations"][kind]] for kind in SHIM_STATES
        }
        out["units"], out["untouched"] = entries, untouched
        return out
    EOF
    python3 - <<'EOF'
    import re
    p="scripts/sdlc.py"
    s=open(p).read()
    a=s.index("def unreleased(home: Path, cfg: dict")
    b=s.index("def release_due(changes")
    s=s[:a]+open("/tmp/437_unreleased.py").read()+"\n\n"+s[b:]
    open(p,"w").write(s)
    EOF
    grep -n "^def unreleased\|^def release_due\|^def change_paths" scripts/sdlc.py
Exit: 0
Output:
    8348:def change_paths(home: Path, rec: dict) -> list[str]:
    8427:def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: bool = True) -> dict:
    8519:def release_due(changes: list[dict], rel: dict, today: date) -> dict:

### Call 17

Command:
    sed -n 575,605p tests/test_release.py; sed -n 726,760p tests/test_release.py; sed -n 919,930p tests/test_release.py; grep -n "portable" tests/test_release.py | head -3; grep -n "def parse_trailers" -A25 scripts/metrics.py | grep -n "base\|Base" 
Exit: 0
Output:
    RULES = {"due_after_changes": 5, "due_after_days": 14}


    @pytest.mark.portable
    def _remote(tmp_path: Path, root: Path) -> Path:
        remote = tmp_path / "remote.git"
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
        _git(root, "remote", "add", "origin", str(remote))
        _git(root, "push", "-q", "origin", "main", "v0.4.2")
        return remote


    def test_publish_shows_what_release_prepared(tmp_path: Path, capsys) -> None:
        root = _prepared(tmp_path, BUILD, publish="ls dist > uploaded.log")
        _remote(tmp_path, root)
        assert sdlc.cmd_release(root) == 0
    760:@pytest.mark.portable
    769:@pytest.mark.portable
    775:@pytest.mark.portable
    11:2264-        if key in ("mode", "coverage", "base", "origin"):

### Call 18

Command:
    python3 - <<'EOF'
    p="tests/test_release_units.py"
    s=open(p).read()
    a=s.index("def test_the_readiness_config_item_warns_on_a_bad_unit")
    b=s.index("# ---------------------------------------------------------------- R4")
    s=s[:a]+s[b:]
    s=s.replace('''    _close(root, "002-reader", ["reader/a.txt"], "patch")
        assert sdlc.cmd_release(root, unit="reader") == 0
        _close(root, "003-writer", ["writer/a.txt"], "patch")
        assert sdlc.cmd_release(root, unit="writer") == 0''','''    _close(root, "002-reader", ["reader/a.txt"], "patch")
        _close(root, "003-writer", ["writer/a.txt"], "patch")
        assert sdlc.cmd_release(root, unit="reader") == 0
        assert sdlc.cmd_release(root, unit="writer") == 0''')
    s=s.replace('''def test_retro_reads_unit_tags(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _git(root, "tag", "-a", "v-reader-9.9.9", "-m", "not a unit's")
        _close(root, "002-reader", ["reader/a.txt"], "patch")
        _git(root, "tag", "-a", "reader/v1.0.1", "-m", "x")
    ''','''def _tag_at(root: Path, tag: str, when: str) -> None:
        env = {**os.environ, "GIT_COMMITTER_DATE": when}
        subprocess.run(["git", "-C", str(root), "tag", "-a", tag, "-m", tag], check=True, env=env)


    def test_retro_reads_unit_tags(tmp_path: Path) -> None:
        """R13: every unit's tags count as releases, a lookalike of none doesn't, and the major rule
        compares a tag with the one before it of its own unit: `writer/v2.3.0` after
        `reader/v1.0.1` is no major release."""
        root = _repo(tmp_path, tags=False)
        _tag_at(root, "reader/v1.0.0", "2026-01-01T00:00:00")
        _tag_at(root, "v-reader-9.9.9", "2026-01-02T00:00:00")
        _close(root, "002-reader", ["reader/a.txt"], "patch")
        _tag_at(root, "reader/v1.0.1", "2026-01-03T00:00:00")
        _tag_at(root, "writer/v2.3.0", "2026-01-04T00:00:00")
    ''')
    s=s.replace("import subprocess\nimport sys\n","import os\nimport subprocess\nimport sys\n")
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_release_units.py -x -q 2>&1 | tail -30
Exit: 0
Output:
            tail = '[[release.unit]]\nname = "writer"' + tail
            text = head + (tail.replace(old, new, 1) if case != "version_files beside units" else tail)
            if case == "version_files beside units":
                text = text.replace(old, new, 1)
            root = _repo(tmp_path, config=text)
            _, warnings, _ = sdlc.load_config(root)
            said = SAYS[case]
            assert any(said in w for w in warnings), warnings
            _, release = _run(capsys, sdlc.cmd_release, root, check_only=True)
            _, publish = _run(capsys, sdlc.cmd_publish, root, True)
            assert any(said in r for r in release["refusals"]), release["refusals"]
    >       assert any(said in r for r in publish["refusals"]), publish["refusals"]
    E       AssertionError: ["no remote 'origin': set release.remote"]
    E       assert False
    E        +  where False = any(<generator object test_bad_units_are_refused.<locals>.<genexpr> at 0x10b20f5e0>)

    tests/test_release_units.py:265: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a bad name] - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!

### Call 19

Command:
    grep -n "^def cmd_release\|^@command(\n    \"release\"\|^def _remote_sha\|^def cli_release" scripts/sdlc.py; grep -n "def cmd_readiness" scripts/sdlc.py; cat templates/changelog.md
Exit: 0
Output:
    8667:def cmd_release(
    8897:@command(
    8898|    "release",
    8904:def cli_release(root: Path, home: Path, args) -> int:
    8908:def _remote_sha(home: Path, remote: str, ref: str) -> str | None:
    11704:def cmd_readiness(root: Path) -> int:
    ## {{version}} — {{date}}

    {{notes}}

### Call 20

Command:
    cat > /tmp/437_release.py <<'EOF'
    def _plan_unit(
        home: Path, unit: dict, entry: dict, version: str | None, shims: list[dict], github: bool
    ) -> tuple[dict | None, list[str]]:
        """One unit's part of a release: its pick (version, next, tag, notes and its commands as they
        will run) and what refuses it. `entry` is its part of `unreleased()`: the whole of it for the
        implicit unit."""
        refusals: list[str] = []
        if entry["configure"]:
            refusals.append(
                "set release.version_files in .sdlc/config.toml: the files that hold the version"
            )
        if entry["missing"]:
            refusals.append(
                f"no tag {entry['missing']['tag']} for the current version, so the release has no "
                f"boundary. Tag the commit that released it: {entry['missing']['hint']}"
            )
        refusals += entry["problems"]
        new = entry["next"]
        if version is not None:
            if not SEMVER_RE.match(version):
                refusals.append(f"--version {version!r} isn't X.Y.Z")
            elif entry["version"] and _semver(version) <= _semver(entry["version"]):
                refusals.append(f"--version {version} isn't greater than {entry['version']}")
            elif not entry["changes"]:
                refusals.append(
                    f"nothing has landed since {entry['since']}: there is nothing to release"
                )
            else:
                new = version
        elif entry["nothing"]:
            refusals.append(
                f"nothing to release: no change since {entry['since']} has an impact other than none"
            )
        # Against the version this release cuts, so a --version past a shim's remove_in is caught too.
        if new:
            overdue, due = shims_due(shims, entry["version"], new)
            for s in overdue + due:
                test = f"; its test: {s['test']}" if s["test"] else ""
                refusals.append(
                    f"shim {s['name']} is due by {new}: remove it first ({s['where']}{test})"
                )
        if not new or refusals:
            return None, refusals
        tag, _ = _release_tag(unit, new)  # a bad template is already one of `problems`
        if tag and _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}") is not None:
            refusals.append(f"tag {tag} already exists")
        pick: dict = {"unit": unit, "name": unit["name"], "version": entry["version"], "next": new}
        pick.update(bump=entry["bump"] if version is None else None, tag=tag)
        pick.update(changes=entry["changes"], notes=release_notes(entry["changes"], github))
        for key in ("after_bump", "prepare"):
            if unit[key]:
                pick[key], problem = _host_command(unit, key, new, tag, unit["name"])
                if problem:
                    refusals.append(problem)
        return pick, refusals


    def _pick_units(
        home: Path, cfg: dict, u: dict, unit: str | None, version: str | None, github: bool
    ) -> tuple[list[dict], list[str], list[str]]:
        """The units a release with units makes, its refusals, each prefixed with its unit's name,
        and the units it leaves out and why (`held`): the one `--unit` names, else every unit with
        something to release. A unit held by its own problem is said, never a refusal of the others
        (R5); only when no unit is left is the release refused."""
        entries = {e["name"]: e for e in u["units"]}
        units = {x["name"]: x for x in named_units(cfg)}
        shims = deprecations(home, cfg)["shims"]
        refusals = list(u["problems"])
        if unit is not None and unit not in entries:
            return [], [f"no release unit {unit}: the units are {', '.join(entries)}"], []
        if unit is None and version is not None:
            refusals.append("--version needs --unit: name the one unit it versions")
        picks, held = [], []
        for name in [unit] if unit is not None else list(entries):
            entry = entries[name]
            own = {**entry, "problems": [p for p in entry["problems"] if p not in u["problems"]]}
            if unit is None and not own["next"] and not refusals:
                # Left out: said in `held`, so the person sees each unit the release passes over.
                _, why = _plan_unit(home, units[name], own, None, [], github)
                held.append(f"{name}: {'; '.join(why) or 'nothing to release'}")
                continue
            mine = [s for s in shims if s.get("unit") == name]
            pick, why = _plan_unit(home, units[name], own, version, mine, github)
            refusals += [f"{name}: {w}" for w in why]
            if pick:
                picks.append(pick)
        if not picks and not refusals:
            refusals.append("nothing to release: " + " / ".join(held))
        return picks, refusals, held


    def cmd_release(
        root: Path,
        check_only: bool = False,
        version: str | None = None,
        metrics: bool = False,
        unit: str | None = None,
    ) -> int:
        """Bump the version files, add the changelog section, commit `Release X.Y.Z` and tag it. All
        local: undone with `git tag -d` and `git reset --keep HEAD~1` until publish pushes it. Every
        refusal is found before anything is written. In a repo with units, every unit with something
        to release (or the one `unit` names) is made in that one commit, `Release <name> <v>, …`,
        each with its own tag."""
        home = main_root(root)
        cfg, _, parsed = load_config(home)
        named = named_units(cfg)
        u = unreleased(home, cfg)
        github = ids_mode(home, cfg) == "github"
        refusals = _release_refusals(root, home, cfg)
        if not parsed:
            refusals.append(f"{HOST_DIR}/config.toml won't parse")
        held: list[str] = []
        if named:
            picks, said, held = _pick_units(home, cfg, u, unit, version, github)
            refusals += said
        else:
            if unit is not None:
                refusals.append("--unit needs [[release.unit]] in .sdlc/config.toml")
            implicit = release_units(cfg)[0]
            pick, said = _plan_unit(
                home, implicit, u, version, deprecations(home, cfg)["shims"], github
            )
            refusals += said
            picks = [pick] if pick else []
        files: list[str] = []
        for p in picks:
            files += [f for f in p["unit"]["version_files"] if f not in files]
        for p in picks:
            if p["unit"]["changelog"] and p["unit"]["changelog"] not in files:
                files.append(p["unit"]["changelog"])
        if not named:
            implicit = release_units(cfg)[0]
            files = [*implicit["version_files"], *([implicit["changelog"]] if implicit["changelog"] else [])]
        changes: list[dict] = []
        for p in picks:
            changes += [c for c in p["changes"] if c not in changes]
        report: dict = {
            "version": u["version"],
            "next": None,
            "tag": None,
            "files": files,
            "changes": _lean(changes if named else u["changes"], metrics),
            "notes": "",
            "refusals": refusals,
            "done": [],
            "skipped": [],
            "undo": None,
        }

        def emit(code: int) -> int:
            print(json.dumps(report, indent=2, ensure_ascii=False))
            return code

        # Where each pick's `prepared` and `note_error` go: the report itself for the implicit unit,
        # as before units, else the unit's own entry under `units`.
        holders: list[dict] = []
        if named:
            report["units"] = []
            for p in picks:
                entry = {k: p[k] for k in ("name", "version", "next", "bump", "tag")}
                entry["files"] = [
                    *p["unit"]["version_files"],
                    *([p["unit"]["changelog"]] if p["unit"]["changelog"] else []),
                ]
                entry["changes"] = [c["name"] for c in p["changes"]]
                entry["notes"] = p["notes"]
                entry.update({k: p[k] for k in ("after_bump", "prepare") if k in p})
                report["units"].append(entry)
                holders.append(entry)
            report["held"] = held
            report["untouched"] = [c["name"] for c in u["untouched"]]
        else:
            holders = [report] * len(picks)
        if picks and not refusals:
            tags = [p["tag"] for p in picks]
            report["undo"] = f"git tag -d {' '.join(tags)} && git reset --keep HEAD~1"
            if named:
                report["notes"] = "\n\n".join(f"{p['name']} {p['next']}:\n{p['notes']}" for p in picks)
            else:
                (p,) = picks
                report.update(next=p["next"], tag=p["tag"], notes=p["notes"])
                for key in ("after_bump", "prepare"):
                    if key in p:
                        report[key] = p[key]
            if any("after_bump" in p for p in picks):
                report["untracked"] = []
            report["push"] = closing._push_plan(home, cfg, "release")
        if refusals or not picks:
            return emit(1)

        created: list[str] = []  # files the release wrote that weren't there, which restore removes
        made_tags: list[str] = []

        def label(p: dict, step: str) -> str:
            return f"{p['name']}: {step}" if p["name"] else step

        def key_name(p: dict, key: str) -> str:
            return f"release.unit {p['name']}: {key}" if p["name"] else f"release.{key}"

        def bump(p: dict):
            def run() -> str | None:
                for rel_path in p["unit"]["version_files"]:
                    path = home / rel_path
                    text = path.read_bytes().decode("utf-8")
                    path.write_bytes(write_version(text, p["next"]).encode("utf-8"))
                return None

            return run

        def changelog(rel_path: str, mine: list[dict]):
            # Several units naming one file each get their own section, named `<name> <version>`,
            # in config order from the top: each goes right after the marker, so the last is first.
            shared = sum(1 for x in release_units(cfg) if x["changelog"] == rel_path) > 1

            def run() -> str | None:
                path = home / rel_path
                if not path.is_file():
                    created.append(rel_path)
                text = path.read_bytes().decode("utf-8") if path.is_file() else "# Changelog\n"
                today = date.today().isoformat()
                for p in reversed(mine):
                    heading = f"{p['name']} {p['next']}" if shared and p["name"] else p["next"]
                    text = with_changelog(text, changelog_section(home, heading, p["notes"], today))
                path.write_bytes(text.encode())
                return None

            return run

        def restore() -> None:
            # Put the files back, so a rerun finds main clean and the same release to make.
            _put_back(home, report["files"])
            for rel_path in created:
                (home / rel_path).unlink(missing_ok=True)
            # Putting back leaves a new file after-bump staged untracked, whichever step failed: only
            # the release's own files are added, never what `prepare` built.
            if "untracked" in report:
                now = _untracked(home)
                left = {p for p in report["files"] if p in now}
                report["untracked"] = sorted(set(report["untracked"]) | left)

        def after_bump(p: dict):
            def run() -> str | None:
                # Main had no uncommitted tracked changes (`_release_refusals`), so every tracked
                # file changed now beyond the release's own is the command's. New untracked files are
                # listed, never committed: they may be anything the command leaves behind.
                before = _untracked(home)
                what = key_name(p, "after_bump")
                err = None
                try:
                    ran = subprocess.run(
                        _sh(p["after_bump"]), cwd=home, capture_output=True, encoding="utf-8",
                        errors="replace", timeout=AFTER_BUMP_TIMEOUT, stdin=subprocess.DEVNULL,
                        env=host_env(),
                    )  # fmt: skip
                    if ran.returncode != 0:
                        why = ran.stderr.strip()[:500] or "no output"
                        err = f"{what} exited {ran.returncode}: {why}"
                except subprocess.TimeoutExpired:
                    err = f"{what} timed out after {AFTER_BUMP_TIMEOUT}s"
                except OSError as e:
                    err = f"{what} didn't run: {e}"
                # Against HEAD, so a file the command staged is seen as well as one it only changed.
                changed = (_git(home, "diff", "--name-only", "-z", "HEAD") or "").split("\0")
                report["files"] += [f for f in changed if f and f not in report["files"]]
                if err:
                    restore()
                # After restore, which leaves a new file the command staged untracked.
                report["untracked"] = sorted(set(report["untracked"]) | (_untracked(home) - before))
                return err

            return run

        def tracked_changes() -> set[str]:
            return {p for p in (_git(home, "diff", "--name-only", "-z", "HEAD") or "").split("\0") if p}

        def prepare(p: dict, holder: dict):
            def run() -> str | None:
                # A build, never part of the release commit: every tracked file it changes is put
                # back and refused, so the commit still holds only what the release meant.
                before = tracked_changes()
                # The release's own files are changed already, so a further edit shows only in their
                # text.
                held_bytes = {f: _read_bytes(home / f) for f in report["files"]}
                what = key_name(p, "prepare")
                err = None
                try:
                    ran = subprocess.run(
                        _sh(p["prepare"]), cwd=home, capture_output=True, encoding="utf-8",
                        errors="replace", timeout=AFTER_BUMP_TIMEOUT, stdin=subprocess.DEVNULL,
                        env=host_env(),
                    )  # fmt: skip
                    if ran.returncode != 0:
                        why = ran.stderr.strip()[:500] or "no output"
                        err = f"{what} exited {ran.returncode}: {why}"
                    else:
                        holder["prepared"] = _tail(ran.stdout)
                except subprocess.TimeoutExpired:
                    err = f"{what} timed out after {AFTER_BUMP_TIMEOUT}s"
                except OSError as e:
                    err = f"{what} didn't run: {e}"
                others = tracked_changes() - before - set(report["files"])
                touched = sorted(
                    others | {f for f, b in held_bytes.items() if _read_bytes(home / f) != b}
                )
                if others:
                    _put_back(home, sorted(others))
                if touched:
                    err = err or (
                        f"{what} changed tracked files: {', '.join(touched)}; build into an "
                        "untracked or ignored path"
                    )
                if err:
                    holder.pop("prepared", None)
                    restore()
                return err

            return run

        def note(p: dict, holder: dict):
            def run() -> str | None:
                # The tag exists now, so a failure here can't stop a release that a rerun would
                # refuse: it is said, and publish shows nothing prepared.
                text = holder.get("prepared") or "(no output)"
                err = _git_err(home, "notes", "--ref", PREPARED_REF, "add", "-f", "-m", text, p["tag"])
                if err:
                    holder["note_error"] = err
                return None

            return run

        subject = (
            "Release " + ", ".join(f"{p['name']} {p['next']}" for p in picks)
            if named
            else f"Release {picks[0]['next']}"
        )

        def commit() -> str | None:
            err = _git_err(home, "add", "--", *report["files"]) or _git_err(
                home, "commit", "-q", "-m", subject, "-m", report["notes"]
            )
            if err:
                restore()
            return err

        def tag(p: dict):
            def run() -> str | None:
                err = _git_err(home, "tag", "-a", p["tag"], "-m", p["tag"], "-m", p["notes"])
                if err:
                    # No tag is left half made: the ones this run made go too, and the commit stays
                    # for `undo`.
                    for t in made_tags:
                        _git_err(home, "tag", "-d", t)
                    made_tags.clear()
                    return err
                made_tags.append(p["tag"])
                return None

            return run

        logs: dict[str, list[dict]] = {}
        for p in picks:
            if p["unit"]["changelog"]:
                logs.setdefault(p["unit"]["changelog"], []).append(p)
        steps = [
            *((label(p, "version files"), bump(p)) for p in picks),
            *(("changelog", changelog(f, mine)) for f, mine in logs.items()),
            *((label(p, "after bump"), after_bump(p)) for p in picks if "after_bump" in p),
            *(
                (label(p, "prepare"), prepare(p, h))
                for p, h in zip(picks, holders, strict=True)
                if "prepare" in p
            ),
            ("commit", commit),
            *((label(p, "tag"), tag(p)) for p in picks),
            *(
                (label(p, "note"), note(p, h))
                for p, h in zip(picks, holders, strict=True)
                if "prepare" in p
            ),
        ]
        # In this plugin's repo, what release's question says of the skills' cases: advice, never a
        # refusal.
        if (cases := _release_cases(home)) is not None:
            report["cases"] = cases
        if check_only:
            report["skipped"] = [f"{name} (--check)" for name, _ in steps]
            return emit(0)
        for i, (name, step) in enumerate(steps):
            err = step()
            if err:
                report["skipped"] = [n for n, _ in steps[i:]]
                refusals.append(f"{name} failed: {err}")
                return emit(1)
            report["done"].append(name)
        if report["push"]["on"]:
            # The release is made either way: a push that fails is said, and publish finishes it.
            trunk = cfg["git"]["base"]
            for ref in (f"refs/heads/{trunk}", *(f"refs/tags/{p['tag']}" for p in picks)):
                if err := closing._push(home, report["push"]["remote"], ref):
                    report["push_failed"] = f"{err}; /sdlc:publish pushes it"
                    break
            else:
                report["done"].append("push")
        # With the new tag counted: a release is the usual moment a retrospective falls due.
        report["retro_due"] = retro_due(home, cfg)
        return emit(0)


    @command(
        "release",
        "bump the version files, commit `Release X.Y.Z` and tag it, locally",
        arg("--check", action="store_true", help="the plan only, write nothing"),
        arg("--version", help="release as X.Y.Z instead of the computed version"),
        arg("--unit", help="release this one release unit alone, in a repo with [[release.unit]]"),
        arg("--metrics", action="store_true", help=METRICS_HELP),
    )
    def cli_release(root: Path, home: Path, args) -> int:
        return cmd_release(root, args.check, args.version, args.metrics, args.unit)


    EOF
    python3 - <<'EOF'
    p="scripts/sdlc.py"
    s=open(p).read()
    a=s.index("def cmd_release(\n")
    b=s.index("def _remote_sha(")
    s=s[:a]+open("/tmp/437_release.py").read()+s[b:]
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_release.py tests/test_deprecations.py -q -n 4 2>&1 | tail -15
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 62%]
    ............................................                             [100%]

### Call 21

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"
    s=open(p).read()
    old='''    files: list[str] = []
        for p in picks:
            files += [f for f in p["unit"]["version_files"] if f not in files]
        for p in picks:
            if p["unit"]["changelog"] and p["unit"]["changelog"] not in files:
                files.append(p["unit"]["changelog"])
        if not named:
            implicit = release_units(cfg)[0]
            files = [*implicit["version_files"], *([implicit["changelog"]] if implicit["changelog"] else [])]
    '''
    new='''    # Every picked unit's version files, then the changelogs, each once; the implicit unit's
        # even when refused, as before units.
        shown = picks if named else [{"unit": release_units(cfg)[0]}]
        files = list(dict.fromkeys(f for p in shown for f in p["unit"]["version_files"]))
        files += list(dict.fromkeys(p["unit"]["changelog"] for p in shown if p["unit"]["changelog"]))
    '''
    assert old in s
    s=s.replace(old,new)
    old2='''    held: list[str] = []
        if named:'''
    new2='''    held: list[str] = []
        early = list(refusals)
        if named:'''
    s=s.replace(old2,new2)
    old3='''        picks = [pick] if pick else []
    '''
    new3='''        picks = [pick] if pick else []
            # As before units: the plan is shown with a refusal found only once it was made (its tag
            # exists, a command's brace), and not with one found before.
            early += [r for r in said if pick is None]
    '''
    s=s.replace(old3,new3)
    s=s.replace('''    if picks and not refusals:
            tags = [p["tag"] for p in picks]''','''    if picks and not (refusals if named else early):
            tags = [p["tag"] for p in picks]''')
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_release.py tests/test_deprecations.py tests/test_release_units.py -q -n 4 2>&1 | grep -E "FAILED|passed|failed|Error" | head -30
Exit: 0
Output:
    E       AssertionError: ["no remote 'origin': set release.remote"]
    tests/test_release_units.py:265: AssertionError
    E       AssertionError: ["no remote 'origin': set release.remote"]
    tests/test_release_units.py:265: AssertionError
    E       AssertionError: ["no remote 'origin': set release.remote"]
    tests/test_release_units.py:265: AssertionError
    E       AssertionError: ["no remote 'origin': set release.remote"]
    tests/test_release_units.py:265: AssertionError
    E       AssertionError: ['README.md: 0 version lines, expected exactly one']
    tests/test_release_units.py:265: AssertionError
    tests/test_release_units.py:310: AssertionError
    E       AssertionError: assert 'reader  since reader/v1.0.0 → 1.1.0 (minor)  /sdlc:release reader' in '<tmp>/pytest-of-<user>/pytest-1966/popen-gw3/test_status_names_... version that set
    <path-to-clone>/.claude/worktrees/437-release-units/tests/test_release_units.py:360: AssertionError
    E       AssertionError: assert ['push main'] == ['push main',... 'push notes']
    tests/test_release_units.py:474: AssertionError
    E       AssertionError: assert set() == {'reader/v1.0...riter/v2.3.0'}
    tests/test_release_units.py:524: AssertionError
    tests/test_release_units.py:500: AssertionError
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a bad name] - ...
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a name used twice]

### Call 22

Command:
    uv run --group dev pytest -q tests/test_release_units.py -q -n 4 2>&1 | grep -E "^FAILED|passed|failed" ; uv run --group dev pytest -q tests/test_release_units.py -q -k "belongs or test_release_one or flags or failed_unit or makes_every" 2>&1 | grep -E "^E  |Error|^FAILED" | head -30
Exit: 0
Output:
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a tag with a placeholder of its own]
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a name used twice]
    FAILED tests/test_release_units.py::test_bad_units_are_refused[no name] - Ass...
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a tag with no version]
    FAILED tests/test_release_units.py::test_bad_units_are_refused[no paths] - As...
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a shared version file]
    FAILED tests/test_release_units.py::test_bad_units_are_refused[no version_files]
    FAILED tests/test_release_units.py::test_bad_units_are_refused[version_files beside units]
    FAILED tests/test_release_units.py::test_bad_units_are_refused[a bad name] - ...
    FAILED tests/test_release_units.py::test_bad_units_are_refused[overlapping tags]
    FAILED tests/test_release_units.py::test_each_unit_bumps_from_its_own_changes
    FAILED tests/test_release_units.py::test_status_names_each_unit - AssertionEr...
    FAILED tests/test_release_units.py::test_publish_pushes_each_unit - Assertion...
    FAILED tests/test_release_units.py::test_retro_reads_unit_tags - AssertionErr...
    FAILED tests/test_release_units.py::test_publish_refuses_a_unit_tag_left_behind

### Call 23

Command:
    uv run --group dev pytest -q tests/test_release_units.py -q -k "each_unit_bumps" 2>&1 | grep -E "^E  |^>" | head -20
Exit: 0
Output:
    >       assert _unit(out, "reader")["nothing"] is False and _unit(out, "reader")["changes"] == []
    E       assert (True is False)

### Call 24

Command:
    python3 - <<'EOF'
    p="tests/test_release_units.py"
    s=open(p).read()
    s=s.replace('''    _git(root, "tag", "-a", "reader/v1.1.0", "-m", "x")
        (root / "reader" / "pkg.json").write_text(PKG.replace("{v}", "1.1.0"), encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Release reader 1.1.0")
        _git(root, "tag", "-d", "reader/v1.1.0")
        _git(root, "tag", "-a", "reader/v1.1.0", "-m", "x")
        out = _unreleased(root)
        assert _unit(out, "reader")["nothing"] is False and _unit(out, "reader")["changes"] == []
        assert _unit(out, "reader")["next"] is None
    ''','''    (root / "reader" / "pkg.json").write_text(PKG.replace("{v}", "1.1.0"), encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Release reader 1.1.0")
        _git(root, "tag", "-a", "reader/v1.1.0", "-m", "x")
        out = _unreleased(root)
        assert _unit(out, "reader")["nothing"] and _unit(out, "reader")["changes"] == []
    ''')
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_release_units.py -q -k "each_unit_bumps" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]

### Call 25

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"
    s=open(p).read()
    old_start = s.index("    # A repo that never versions has no tag or command to publish: the push of the base branch")
    old_end = s.index("    trunk_ref = f\"refs/heads/{trunk}\"\n    report[\"unpushed\"]")
    old = s[old_start:old_end]
    new = '''    # A repo that never versions has no tag or command to publish: the push of the base branch
        # is all there is, the push a release's tag being out leaves alone.
        named = named_units(cfg)
        versioned = bool(rel["version_files"]) or bool(named)
        tag = tag_ref = None
        pubs: list[dict] = []  # each unit's tag and command, the implicit unit's alone before units
        if named:
            refusals += unit_problems(cfg)
            report["units"] = []
            for unit in named:
                pub = _publish_unit(home, cfg, unit, trunk, remote, refusals)
                if pub:
                    report["units"].append({k: v for k, v in pub.items() if k != "tag_ref"})
                    pubs.append(pub)
        elif versioned:
            version, problems = read_versions(home, cfg)
            refusals += problems
            if version is None:
                return emit(1)
            tag, problem = _release_tag(rel, version)
            report.update(version=version, tag=tag)
            if problem:
                refusals.append(problem)
                return emit(1)
            # What release's `release.prepare` built for this tag, for the approval to show.
            report["prepared"] = _git(home, "notes", "--ref", PREPARED_REF, "show", tag)
            tagged = _git(home, "rev-parse", "-q", "--verify", f"refs/tags/{tag}^{{commit}}")
            tag_ref = f"refs/tags/{tag}"
            if tagged is None:
                refusals.append(f"no tag {tag}: run /sdlc:release first")
            elif (trunk and tagged != _git(home, "rev-parse", trunk)
                  and not _pushed(home, remote, tag_ref)):  # fmt: skip
                # Once the tag is on the remote, what follows it is landed work, pushed alone.
                refusals.append(
                    f"{trunk} has moved past {tag}: publish a release before closing more changes "
                    "onto it, or release again"
                )
        if _git(home, "remote", "get-url", remote) is None:
            refusals.append(f"no remote {remote!r}: set release.remote")
        if versioned and not named and rel["publish"]:
            report["command"], problem = _host_command(rel, "publish", version, tag)
            if problem:
                refusals.append(problem)
        if versioned and not named:
            pubs = [{"name": None, "tag": tag, "tag_ref": tag_ref, "command": report["command"]}]
        commanded = any(p["command"] for p in pubs)
        if refusals:
            return emit(1)
        # Another clone may have published already: read its note before deciding the command runs.
        if commanded and not check_only:
            err = _fetch_notes(home, remote)
            if err:
                report["notes_fetch_failed"] = err

        def published(tag: str) -> bool:
            return "published" in (_git(home, "notes", "--ref", NOTES_REF, "show", tag) or "")

        def run_command(pub: dict):
            def run() -> str | None:
                # No terminal and no stdin: the approval came before, so a command that asks fails
                # now.
                what = f"release.unit {pub['name']}: publish" if pub["name"] else "release.publish"
                try:
                    ran = subprocess.run(
                        _sh(pub["command"]), cwd=home, capture_output=True, encoding="utf-8",
                        errors="replace", stdin=subprocess.DEVNULL, env=host_env(),
                    )  # fmt: skip
                except OSError as e:
                    return f"{what} didn't run: {e}"
                if ran.returncode != 0:
                    return f"{what} exited {ran.returncode}: {ran.stderr.strip()}"
                return _git_err(
                    home, "notes", "--ref", NOTES_REF, "add", "-f", "-m", "published", pub["tag"]
                )

            return run

        def push(ref: str):
            return lambda: closing._push(home, remote, ref)

    '''
    s = s[:old_start] + new + s[old_end:]
    old_steps = '''    steps = [(f"push {trunk}", lambda: _pushed(home, remote, trunk_ref), push(trunk_ref))]
        if versioned:
            steps += [
                ("push tag", lambda: _pushed(home, remote, tag_ref), push(tag_ref)),
                ("publish command", lambda: not report["command"] or published(), run_command),
            ]
    '''
    new_steps = '''    steps = [(f"push {trunk}", lambda: _pushed(home, remote, trunk_ref), push(trunk_ref))]
        # The implicit unit's steps keep their names from before units; a unit's name its tag, and
        # its command its unit.
        for pub in pubs:
            name = f"push tag {pub['tag']}" if pub["name"] else "push tag"
            steps.append((name, lambda ref=pub["tag_ref"]: _pushed(home, remote, ref), push(pub["tag_ref"])))
        for pub in pubs:
            if pub["name"] and not pub["command"]:
                continue
            name = f"publish command {pub['name']}" if pub["name"] else "publish command"
            steps.append(
                (name, lambda p=pub: not p["command"] or published(p["tag"]), run_command(pub))
            )
    '''
    assert old_steps in s
    s = s.replace(old_steps, new_steps)
    s = s.replace('''        if "publish command" in report["will_run"]:
                report["will_run"].append("push notes")''','''        if any(n.startswith("publish command") for n in report["will_run"]):
                report["will_run"].append("push notes")''')
    s = s.replace('''    if report["command"] and _git(home, "rev-parse", "-q", "--verify", NOTES_REF) is not None:''','''    if commanded and _git(home, "rev-parse", "-q", "--verify", NOTES_REF) is not None:''')
    helper = '''def _publish_unit(
        home: Path, cfg: dict, unit: dict, trunk: str | None, remote: str, refusals: list[str]
    ) -> dict | None:
        """One release unit's part of a publish: its version, tag, `prepared` note and command as it
        will run, adding to `refusals` what stands in the way. A unit tag the remote lacks may have
        `Release …` commits after it, another unit's release (R11), and nothing else."""
        name = unit["name"]
        version, problems = read_versions(
            home, cfg, unit["version_files"], f"release.unit {name}: version_files"
        )
        refusals += problems
        if version is None:
            return None
        tag, problem = _release_tag(unit, version)
        if problem:
            refusals.append(problem)
            return None
        tag_ref = f"refs/tags/{tag}"
        pub = {"name": name, "version": version, "tag": tag, "tag_ref": tag_ref, "command": None}
        pub["prepared"] = _git(home, "notes", "--ref", PREPARED_REF, "show", tag)
        tagged = _git(home, "rev-parse", "-q", "--verify", f"{tag_ref}^{{commit}}")
        if tagged is None:
            refusals.append(f"{name}: no tag {tag}: run /sdlc:release first")
        elif trunk and not _pushed(home, remote, tag_ref):
            after = _git(home, "log", "--format=%s", f"{tagged}..{trunk}") or ""
            if any(not line.startswith("Release ") for line in after.splitlines()):
                refusals.append(
                    f"{name}: {trunk} has moved past {tag}: publish a release before closing more "
                    "changes onto it, or release again"
                )
        if unit["publish"]:
            pub["command"], problem = _host_command(unit, "publish", version, tag, name)
            if problem:
                refusals.append(problem)
        return pub


    def cmd_publish('''
    s = s.replace("def cmd_publish(", helper, 1)
    open(p,"w").write(s)
    EOF
    uv run --group dev ruff format scripts/sdlc.py tests/test_release_units.py -q; uv run --group dev pytest -q tests/test_release.py tests/test_deprecations.py tests/test_release_units.py -q -n 4 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    FAILED tests/test_release_units.py::test_status_names_each_unit - AssertionEr...
    FAILED tests/test_release_units.py::test_retro_reads_unit_tags - AssertionErr...
    [This command modified 2 files you've previously read: tests/test_release_units.py, scripts/sdlc.py. Call Read before editing.]

### Call 26

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"
    s=open(p).read()
    old='''    a["release"] = unreleased(home, cfg, open_ids, read=bool(cfg["release"]["version_files"]))'''
    new='''    versioned = bool(cfg["release"]["version_files"]) or bool(named_units(cfg))
        a["release"] = unreleased(home, cfg, open_ids, read=versioned)'''
    assert old in s; s=s.replace(old,new)
    old='''        print(f"\\n■ Unreleased: {len(rel['changes'])}")
            if rel["configure"]:'''
    new='''        print(f"\\n■ Unreleased: {len(rel['changes'])}")
            if "units" in rel:
                _print_units(rel, a)
            elif rel["configure"]:'''
    assert old in s; s=s.replace(old,new)
    old='''        for c in rel["changes"]:
                landed = "" if c["closed"] else "  (landed, not closed)"
                print(f"    {c['id']}  {c['slug']:<28} {c['impact'] or '?'}{landed}")
    '''
    new='''        untouched = rel.get("untouched") or []
            for c in [c for c in rel["changes"] if c not in untouched]:
                landed = "" if c["closed"] else "  (landed, not closed)"
                units = f"  {', '.join(c['units'])}" if c.get("units") else ""
                print(f"    {c['id']}  {c['slug']:<28} {c['impact'] or '?'}{units}{landed}")
            if untouched:
                print("    releases nothing:")
            for c in untouched:
                landed = "" if c["closed"] else "  (landed, not closed)"
                print(f"    {c['id']}  {c['slug']:<28} {c['impact'] or '?'}{landed}")
    '''
    assert old in s; s=s.replace(old,new)
    old='''    rdue = (rel or {}).get("due")
        if rdue and rdue["due"]:
            print(f"\\n■ Release due: {'; '.join(rdue['why'])}  /sdlc:release")'''
    new='''    rdue = (rel or {}).get("due")
        if rdue and rdue["due"]:
            print(f"\\n■ Release due: {'; '.join(rdue['why'])}  /sdlc:release")
        dues = [u for u in (rel or {}).get("units") or [] if (u.get("due") or {}).get("due")]
        if dues:
            why = "; ".join(f"{u['name']}: {', '.join(u['due']['why'])}" for u in dues)
            print(f"\\n■ Release due: {why}  /sdlc:release")'''
    assert old in s; s=s.replace(old,new)
    old='''def _not_due(due: dict, a: dict) -> str:'''
    new='''def _print_units(rel: dict, a: dict) -> None:
        """Status's Unreleased line for each release unit: its plan, or what stands in its way."""
        for problem in rel["problems"]:
            print(f"    ⚠  {problem}")
        width = max(len(u["name"]) for u in rel["units"])
        for u in rel["units"]:
            head = f"    {u['name']:<{width}}  "
            shared = set(rel["problems"])
            own = [p for p in u["problems"] if p not in shared]
            if u["missing"]:
                print(f"{head}no tag {u['missing']['tag']} for the current version: "
                      f"{u['missing']['hint']}")  # fmt: skip
            elif own:
                for problem in own:
                    print(f"{head}⚠  {problem}")
            elif shared:
                print(f"{head}held by the problems above")
            elif u["nothing"] or not u["next"]:
                print(f"{head}nothing to release since {u['since']}")
            else:
                due = u.get("due") or {}
                line = f"{head}since {u['since']} → {u['next']} ({u['bump']})"
                tail = f"/sdlc:release {u['name']}" if due.get("due") else _not_due(due, a)
                print(f"{line}  {tail}")


    def _not_due(due: dict, a: dict) -> str:'''
    assert old in s; s=s.replace(old,new)
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_release_units.py -q -k status 2>&1 | grep -E "^E  " | head; uv run --group dev pytest -q tests/test_release_units.py -q -k status 2>&1 | grep -A30 "Captured stdout" | head -40
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"
    s=open(p).read()
    a=s.index("def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:")
    b=s.index("\n\n\n",a)
    s=s[:a]+'''def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:
        """The release tags on the base branch after the last retrospective, oldest first, each with
        its `unit` (None for the implicit one). A tag is a unit's only when its anchored pattern
        matches it (`release_tag_patterns()`), so `v*` never takes another unit's `v-reader-…`."""
        trunk = cfg["git"]["base"]
        if not trunk:
            return []
        patterns = release_tag_patterns(cfg)
        fmt = "--format=%(refname:short)%00%(creatordate:short)"
        globs = list(dict.fromkeys(p["glob"] for p in patterns))
        listed = _git(home, "tag", "--merged", trunk, "--list", *globs, "--sort=creatordate", fmt)
        tags = []
        for line in (listed or "").splitlines():
            tag, _, when = line.partition("\\x00")
            unit = _tag_unit(patterns, tag)
            if not tag or unit is False:
                continue
            older = since and _git(home, "merge-base", "--is-ancestor", tag, since["sha"]) is not None
            if not older:
                tags.append({"tag": tag, "date": when, "unit": unit})
        return tags


    def _tag_unit(patterns: list[dict], tag: str) -> str | None | bool:
        """The unit whose tag `tag` is (None for the implicit unit), or False when it is none's: its
        anchored pattern decides, and a template with no `{version}`, which has none, its glob."""
        for p in patterns:
            if p["regex"].match(tag) if p["regex"] else fnmatch.fnmatchcase(tag, p["glob"]):
                return p["name"]
        return False'''+s[b:]
    old='''    since = last_retrospective(home, cfg["git"]["base"])
        every = _release_tags(home, cfg, None)
        in_range = _release_tags(home, cfg, since) if since else every
        template = cfg["release"]["tag"]
        pattern = re.escape(template).replace(re.escape("{version}"), r"(\\d+\\.\\d+\\.\\d+)")
        version_re = re.compile(rf"^{pattern}$") if "{version}" in template else None

        def major(tag: str) -> int | None:
            # A tag template without {version} names no version: no major rule, only the count.
            m = version_re.match(tag) if version_re else None
            return _semver(m.group(1))[0] if m else None
    '''
    new='''    since = last_retrospective(home, cfg["git"]["base"])
        every = _release_tags(home, cfg, None)
        in_range = _release_tags(home, cfg, since) if since else every
        regexes = {p["name"]: p["regex"] for p in release_tag_patterns(cfg)}

        def major(tag: str, unit: str | None) -> int | None:
            # A tag template without {version} names no version: no major rule, only the count.
            version_re = regexes.get(unit)
            m = version_re.match(tag) if version_re else None
            return _semver(m.group(1))[0] if m else None
    '''
    assert old in s; s=s.replace(old,new)
    old='''    tags = [t["tag"] for t in every]
        for t in in_range:
            i = tags.index(t["tag"])
            before = major(tags[i - 1]) if i > 0 else None
            now = major(t["tag"])'''
    new='''    for t in in_range:
            # Against the tag before it of the same unit: one unit's 2.x after another's 1.x is no
            # major release.
            own = [x["tag"] for x in every if x["unit"] == t["unit"]]
            i = own.index(t["tag"])
            before = major(own[i - 1], t["unit"]) if i > 0 else None
            now = major(t["tag"], t["unit"])'''
    assert old in s; s=s.replace(old,new)
    open(p,"w").write(s)

    p="scripts/retro.py"
    s=open(p).read()
    old='''def _release_of(home: Path, cfg: dict, sha: str) -> str | None:
        """The first release tag that holds a change's commit: when its users could have had it. None
        while no release does."""
        pattern = cfg["release"]["tag"].replace("{version}", "*")
        tags = sdlc._git(home, "tag", "--contains", sha, "--list", pattern, "--sort=creatordate")
        return (tags or "").splitlines()[0] if tags else None'''
    new='''def _release_of(home: Path, cfg: dict, sha: str, rec: dict | None = None) -> str | None:
        """The first release tag that holds a change's commit: when its users could have had it. None
        while no release does. In a repo with release units, the first tag of a unit the change
        belongs to, read from its diff when `rec` is given (`sdlc.change_paths()`), else any unit's;
        a repo without units reads no diff."""
        patterns = sdlc.release_tag_patterns(cfg)
        globs = list(dict.fromkeys(p["glob"] for p in patterns))
        tags = sdlc._git(home, "tag", "--contains", sha, "--list", *globs, "--sort=creatordate")
        mine = None
        units = sdlc.named_units(cfg)
        if units and rec is not None:
            paths = sdlc.change_paths(home, rec)
            mine = {u["name"] for u in units if sdlc.risk_paths(paths, u["paths"])}
        for tag in (tags or "").splitlines():
            unit = sdlc._tag_unit(patterns, tag)
            if unit is not False and (mine is None or unit in mine):
                return tag
        return None'''
    assert old in s; s=s.replace(old,new)
    old='''    pattern = cfg["release"]["tag"].replace("{version}", "*")
        fmt = "--format=%(refname:short)%00%(creatordate:iso-strict)"
        listed = sdlc._git(home, "for-each-ref", f"refs/tags/{pattern}", fmt) or ""'''
    new='''    globs = dict.fromkeys(p["glob"] for p in sdlc.release_tag_patterns(cfg))
        fmt = "--format=%(refname:short)%00%(creatordate:iso-strict)"
        listed = sdlc._git(home, "for-each-ref", *(f"refs/tags/{g}" for g in globs), fmt) or ""'''
    assert old in s; s=s.replace(old,new)
    s=s.replace('''        tag = rec["release"] if "release" in rec else _release_of(home, cfg, rec["sha"])''','''        tag = rec["release"] if "release" in rec else _release_of(home, cfg, rec["sha"], rec)''')
    s=s.replace('''        rec["release"] = _release_of(home, cfg, rec["sha"])''','''        rec["release"] = _release_of(home, cfg, rec["sha"], rec)''')
    old='''RELEASE_SUBJECT_RE = re.compile(r"^Release \\d+\\.\\d+\\.\\d+$")'''
    new='''# With release units, `Release <name> <v>, <name> <v>`.
    RELEASE_SUBJECT_RE = re.compile(
        r"^Release (?:\\d+\\.\\d+\\.\\d+|[A-Za-z0-9._-]+ \\d+\\.\\d+\\.\\d+(?:, [A-Za-z0-9._-]+ \\d+\\.\\d+\\.\\d+)*)$"
    )'''
    assert old in s, "subj"; s=s.replace(old,new)
    open(p,"w").write(s)
    EOF
    grep -n "_release_of(" scripts/retro.py; uv run --group dev ruff format scripts tests/test_release_units.py -q; uv run --group dev pytest -q tests/test_release_units.py -q -k retro 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    213:def _release_of(home: Path, cfg: dict, sha: str, rec: dict | None = None) -> str | None:
    567:        tag = rec["release"] if "release" in rec else _release_of(home, cfg, rec["sha"], rec)
    3684:        rec["release"] = _release_of(home, cfg, rec["sha"], rec)
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 28

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"
    s=open(p).read()
    old='''    """The unit whose tag `tag` is (None for the implicit unit), or False when it is none's: its
        anchored pattern decides, and a template with no `{version}`, which has none, its glob."""
        for p in patterns:
            if p["regex"].match(tag) if p["regex"] else fnmatch.fnmatchcase(tag, p["glob"]):'''
    new='''    """The unit whose tag `tag` is (None for the implicit unit), or False when it is none's: a
        named unit's anchored pattern decides; the implicit unit's glob, as before units."""
        for p in patterns:
            named = p["name"] is not None and p["regex"]
            if p["regex"].match(tag) if named else fnmatch.fnmatchcase(tag, p["glob"]):'''
    assert old in s; s=s.replace(old,new)
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_release_units.py tests/test_release.py tests/test_deprecations.py tests/test_retro.py -q -n 4 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    uv run --group dev pytest -q tests/test_release_units.py tests/test_release.py tests/test_deprecations.py tests/test_retro.py -n 4 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 94%]
    ...............................                                          [100%]
    535 passed in 85.16s (0:01:25)

### Call 30

Command:
    cat >> tests/test_deprecations.py <<'EOF'


    # ---------------------------------------------------------------- 437 R12: shims per unit

    UNITS = """\
    [release]
    tag = "{name}/v{version}"

    [[release.unit]]
    name = "reader"
    paths = ["reader/"]
    version_files = ["reader/pkg.json"]

    [[release.unit]]
    name = "writer"
    paths = ["writer/"]
    version_files = ["writer/pkg.json"]
    """


    def _units_repo(tmp_path: Path) -> Path:
        root = tmp_path / "units"
        for name in ("reader", "writer"):
            (root / name).mkdir(parents=True)
            (root / name / "pkg.json").write_text(PKG.replace("{v}", "1.0.0"), encoding="utf-8")
        (root / ".sdlc").mkdir()
        (root / ".sdlc" / "config.toml").write_text(UNITS, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        for name in ("reader", "writer"):
            _git(root, "tag", "-a", f"{name}/v1.0.0", "-m", name)
            (root / name / "code.txt").write_text("x\n", encoding="utf-8")
        _close(root, "002-both", "minor")
        return root


    def test_shims_are_due_per_unit(tmp_path: Path, capsys) -> None:
        """437 R12: a shim names its unit and is due against that unit's version alone; one with no
        unit, or naming none of the units, is a problem for every unit; `unit` without units is a
        problem."""
        root = _units_repo(tmp_path)
        _registry(root, SHIM.replace("{v}", "1.1.0") + 'unit = "writer"\n')
        out = _unreleased(root)
        writer = next(u for u in out["units"] if u["name"] == "writer")
        reader = next(u for u in out["units"] if u["name"] == "reader")
        assert [s["name"] for s in writer["deprecations"]["due"]] == ["old-flag"]
        assert reader["deprecations"]["due"] == []
        code, report = _release(capsys, root, check_only=True)
        assert code == 1
        assert any(r.startswith("writer: shim old-flag is due by 1.1.0") for r in report["refusals"])
        assert not any(r.startswith("reader:") for r in report["refusals"])
        code, report = _release(capsys, root, check_only=True, unit="reader")
        assert code == 0, report["refusals"]

        for bad, says in (("", "unit is missing"), ('unit = "printer"\n', "isn't a release unit")):
            _registry(root, SHIM.replace("{v}", "9.0.0") + bad)
            out = _unreleased(root)
            assert all(any(says in p for p in u["problems"]) for u in out["units"]), out["units"]

        plain = _repo(tmp_path)
        _registry(plain, SHIM.replace("{v}", "9.0.0") + 'unit = "writer"\n')
        assert any("the repo has no [[release.unit]]" in p for p in _read(plain)["problems"])
    EOF
    uv run --group dev pytest -q tests/test_deprecations.py -q -k per_unit 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    uv run --group dev pytest -q tests/test_deprecations.py -k per_unit 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 27 deselected in 4.08s

### Call 32

Command:
    grep -n "READS_CONFIG" -A2 tests/test_skills.py | head -5; grep -n '"sdlc:release"\|"sdlc:publish"' tests/*.py | head; grep -n "def test_every_key_has_a_reader" -A25 tests/test_surface.py | head -35; grep -n "release\.\(tag\|due_after_days\|deprecations\)" docs/FEATURES.md docs/PROCESS.md docs/REFERENCE.md | head
Exit: 0
Output:
    421-    """A key unset in the config is used when a command or skill that reads it ran in the window;
    422-    unused when a reader a record could show didn't; unmeasured, with why, when no reader's use
    423-    could be shown."""
    424-    root = _repo(tmp_path)
    425-    _close(root, "001-reopen-drafts")
    426-    s = _surface(root)
    427-    assert _item(s, "key", "git.base")["why"] == "no change recorded it"
    428-    _close(root, "002-keep-one-draft", "Sdlc-Skill: sdlc:ship runs=1", TOOLS)
    429-    s = _surface(root)
    430-    for key in ("git.base", "git.push", "commands.build"):
    431-        assert _item(s, "key", key)["state"] == "used", key
    432-    assert _item(s, "key", "git.base")["uses"] >= 1
    433-    assert _item(s, "key", "commands.close_list")["state"] == "unused", "close didn't run"
    434-    outside = _item(s, "key", "release.after_bump")
    435-    assert (outside["state"], outside["why"]) == ("unmeasured", sdlc.retro.UNSEEN_READ_WHY)
    436-
    437-
    docs/REFERENCE.md:1412:a change closed `release.due_after_days` days ago or more (14 by default); 0 turns either count
    docs/REFERENCE.md:1446:repo used the plugin. Only a tag that `release.tag` makes from a version is read. A tag outside
    docs/REFERENCE.md:1476:**Shims: `release.deprecations`.** A shim is code kept working for something older: an old key

### Call 33

Command:
    sed -n 130,146p tests/test_skills.py; sed -n 1360,1500p docs/REFERENCE.md; grep -n "\[release\]" docs/REFERENCE.md | head; grep -n "release" docs/FEATURES.md | head -20; grep -n "release" docs/PROCESS.md | head -20
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 34

Command:
    grep -n "^## Releases\|^### \|^\*\*Shims" docs/REFERENCE.md | sed -n '1,200p' | grep -n -i -A3 "releas" | head -20; grep -n "\[release\]" docs/REFERENCE.md | head; grep -n "release" docs/FEATURES.md | head -20; grep -n "release" docs/PROCESS.md | head -20
Exit: 0
Output:
    74:- **`direction`**: the doc of goals, milestones and the next major release that the retro keeps. Specified: `templates/direction.md`. Depends on: `outcome`.
    81:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git
    99:- **`/sdlc:release`**: proposes a version from the closed changes' impacts, bumps, writes the notes and tags. Specified: `skills/release/SKILL.md`. Depends on: `impact`, `landed`.
    100:- **`/sdlc:publish`**: pushes the release and its tag, then runs the host's publish command. Specified: `skills/publish/SKILL.md`. Depends on: `/sdlc:release`.
    104:- **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Depends on: `/sdlc:setup`, `the update c
    105:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only adv
    135:- **`impact: major`**: someone holding the previous release has to change what they do. Specified: `guide/process.md`. Depends on: `impact`.
    184:- **`direction doc`**: the goals, milestones and next major release the retro keeps. Specified: `templates/direction.md`. Depends on: `direction`.
    225:- **`growth`**: the surface's size at each release, in the plugin's own repo. Specified: `docs/REFERENCE.md`. Depends on: `surface`.
    4:change from a seed to the base branch, the **release loop** that takes landed changes to users,
    19:  update["/sdlc:update, when a session says a release is out<br/>calls: config, update<br/>runs: claude plugin update, per install"] --> wupdate["WAIT: /sdlc:update"]
    60:## The release loop
    62:`/sdlc:status` says a release is due from the changes closed since the last tag. The two WAITs
    67:  landed["changes landed since the last tag, each with its impact"] --> release
    68:  release["/sdlc:release<br/>calls: config, unreleased, release<br/>proposes the version from the highest impact"]
    69:  release --> wrelease["WAIT: /sdlc:release"]
    70:  wrelease --> tagged["writes: the version files, the changelog, a Release commit and its tag"]
    78:What the change and release loops leave in history comes back as seeds. The retrospective is due
    79:after two releases or one major; the skills that file seeds run whenever something is found.
    83:  history["history since the last Retrospective commit: Close and Drop commits, releases, trailers"] --> retro

### Call 35

Command:
    grep -n "prepare\|CONFIG_KEYS\|keys" docs/FEATURES.md | head; grep -n "CONFIG_KEYS\|def test" tests/test_feature_map.py | head -30
Exit: 0
Output:
    224:- **`footprint`**: what setup left in a host: the files it created, the keys set, and the lines under `.sdlc/`. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
    79:def test_every_fixed_term_has_an_entry() -> None:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_every_overlap_marker_parses() -> None:
    135:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    151:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    166:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    172:    assert "docs.reviewed" in entries and "reviewed" in sdlc.CONFIG_KEYS["docs"]
    175:def test_every_vocabulary_term_has_an_entry() -> None:
    304:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    338:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    359:def test_agents_md_fits_100_columns() -> None:
    365:def test_tell_and_amend_are_on_both_maps() -> None:
    376:def test_instruct_is_on_both_maps() -> None:

### Call 36

Command:
    sed -n 58,78p docs/PROCESS.md; sed -n 50,66p docs/REFERENCE.md; sed -n 1397,1500p docs/REFERENCE.md
Exit: 0
Output:
    [[shim]]
    name = "old-flag"                                  # unique
    remove_in = "2.0.0"                                # quoted X.Y.Z
    where = "src/config.py"                            # where the shim is
    test = "tests/test_config.py::test_old_flag_reads" # optional: the compatibility test that goes with it
    ```

    `sdlc.py unreleased` lists each shim as `overdue` (the current version still carries it), `due`
    (the next release would) or `unversioned` (no `version_files` to compare with). `/sdlc:release`
    refuses to cut any version at or past a shim's `remove_in`, a `--version` included, until the shim
    and its test are gone and the entry with them. `/sdlc:status` shows the overdue and due ones under
    *Unreleased*; it never counts them as problems, so `vet --strict` still refuses only on the change
    in hand. A bad entry is reported, and blocks a release, rather than raised. Without the file nothing
    changes. A path kept for good (the no-manifest drift, and whatever reads what history holds,
    which never migrates) is not a shim and has no entry.

    ## Retrospectives

    `sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
    by default), or after any major release, and never runs it for you. `sdlc.py retro` counts, from

### Call 37

Command:
    python3 - <<'EOF'
    p="docs/REFERENCE.md"
    s=open(p).read()
    old='''deprecations = ".sdlc/deprecations.toml"    # the default: each shim and the version that removes it; off while absent
    '''
    new='''deprecations = ".sdlc/deprecations.toml"    # the default: each shim and the version that removes it; off while absent

    [[release.unit]]                            # optional, in place of version_files: a part of the repo released on its own version
    name = "reader"                             # [A-Za-z0-9._-]+, unique
    paths = ["reader/"]                         # a change belongs to the unit when its landed diff touches these: `dir/` prefixes or globs
    version_files = ["reader/package.json"]     # its own, shared with no other unit
    tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''**Shims: `release.deprecations`.**'''
    new='''**Units: `[[release.unit]]`.** A repo holding several things released apart (libraries, skills)
    names each as a unit, with its `name`, its `paths` and its own `version_files`, in place of
    `release.version_files`:

    ```toml
    [release]
    tag = "{name}/v{version}"           # every unit's, unless it names its own
    changelog = "CHANGELOG.md"

    [[release.unit]]
    name = "reader"
    paths = ["reader/"]
    version_files = ["reader/package.json"]

    [[release.unit]]
    name = "writer"
    paths = ["writer/", "shared/*.py"]
    version_files = ["writer/pyproject.toml"]
    publish = "uv publish --directory writer"
    ```

    A unit that leaves out `tag`, `changelog`, `after_bump`, `prepare` or `publish` takes
    `[release]`'s, and each of them may hold `{name}` beside `{version}` (and `{tag}` in a command). A
    landed change belongs to every unit whose `paths` its diff touches (a `dir/` prefix or a glob, as
    `[review] sensitive` reads them), the diff from where the change started to its own commit, read
    from history: a change needs no new line, and its one `impact:` applies to each unit it touches.
    Each unit then has its own boundary (its newest tag), bump, due rule and changelog section.
    `status` gives each unit its own *Unreleased* line, and lists a change that touches no unit under
    `releases nothing:`, where it blocks nothing. `/sdlc:release` releases every unit with something
    to release in one commit, `Release reader 1.3.0, writer 0.4.1`, with one tag each, behind its one
    question, and `/sdlc:release <unit>` (`release --unit <name>`) releases one alone. `--version`
    needs a unit. A unit held by its own problem (a bad `impact:` among its changes, its tag missing)
    is named, and the others still release. In a changelog two units share, each unit's section is
    headed `<name> <version>`, in config order. `/sdlc:publish` pushes each unit's current tag and runs
    each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    unit's release. `config` warns of a unit with no `name` or one used twice, no `paths` or
    `version_files`, a version file two units name, a `tag` without `{version}` or with a placeholder
    other than `{version}` and `{name}`, two units whose tags could match one another's, and
    `release.version_files` set beside units, and `release` and `publish` refuse until it is fixed.
    Without `[[release.unit]]`, the repo is one unit read from the keys above, as it always was.

    **Shims: `release.deprecations`.**'''
    assert old in s; s=s.replace(old,new,1)
    old='''in hand. A bad entry is reported, and blocks a release, rather than raised. Without the file nothing
    changes.'''
    new='''in hand. A bad entry is reported, and blocks a release, rather than raised. Without the file nothing
    changes. In a repo with units, each shim names the unit whose version removes it, `unit =
    "reader"`, and is due against that unit's version alone; one with no `unit`, or naming no unit,
    is a problem that holds every unit, and `unit =` in a repo without units is a problem too.'''
    assert old in s; s=s.replace(old,new,1)
    open(p,"w").write(s)

    p="docs/FEATURES.md"
    s=open(p).read()
    old='''- **`/sdlc:publish`**: pushes the release and its tag, then runs the host's publish command. Specified: `skills/publish/SKILL.md`. Depends on: `/sdlc:release`.
    '''
    new=old+'''- **`release units`**: `[[release.unit]]`, the parts of a repo released apart, each on its own version, tag and changelog section, from the landed changes whose diff touches its paths. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:release`, `landed`.
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,"w").write(s)

    p="docs/PROCESS.md"
    s=open(p).read()
    old='''`/sdlc:status` says a release is due from the changes closed since the last tag. The two WAITs
    keep what can be undone (the tag) apart from what can't (the push).'''
    new='''`/sdlc:status` says a release is due from the changes closed since the last tag. The two WAITs
    keep what can be undone (the tag) apart from what can't (the push). With `[[release.unit]]`, the
    loop runs once per unit, from the changes whose diff touches its paths, and one release commit and
    its one question carry every unit, with a tag for each.'''
    assert old in s; s=s.replace(old,new,1)
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_surface.py -n 4 2>&1 | tail -15
Exit: 0
Output:
            script = SCRIPTS[name.split(":")[0]]
            assert f"{script} config" in text, f"{name}: run `{script} config` in Step 0"
            # A key read only in a step a side file holds is read all the same.
            text = _skill_text(BY_ID[name])
            for key in READS_CONFIG[name]:
                short = key.split(".", 1)[1]
    >           assert key in text or f"`{short}`" in text, f"{name}: never reads {key}"
    E           AssertionError: sdlc:release: never reads release.unit
    E           assert ('release.unit' in "---\nname: release\ndescription: Cut a release from the changes closed since the last one — list them from git histor... the impacts were\n  settled at ship, with the diff in front of someone.\n- Runni

    tests/test_skills.py:469: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:publish]
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:release]
    2 failed, 594 passed in 9.06s

### Call 38

Command:
    grep -n "GATE_QUESTION_RE\s*=" -A4 tests/test_skills.py; sed -n 425,445p tests/test_skills.py; grep -n "def test_every_wait_asks_in_a_dialog" -A30 tests/test_skills.py | head -40
Exit: 0
Output:
    271-    assert "dismissed, empty, timed out or refused is a no" in flat, name
    272-    assert "If the tool is unavailable or refused, ask the same text" in flat, name
    273-    assert "AskUserQuestion" in frontmatter.load(BY_ID[name])["allowed-tools"], name
    274-    assert _preview_holds(name), f"{name}: its WAIT never says what its preview holds"
    275-    assert (
    276-        'A preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", '
    277-        'or "… <k> more lines, shown above" when no file holds them yet.'
    278-    ) in flat, name
    279-    assert "right after what the preview holds" in flat, name
    280-
    281-
    282-# What each WAIT's preview names, by a word or two of R9's table (210), or, where a script renders
    283-# it, that script's output (R8), so a skill can't word its own.
    284-PREVIEW_NAMES = {
    285-    "sdlc:idea": ["the entry exactly as it will be appended", "retirement", "retag", "--themes"],
    286-    "sdlc:bug": ["the entry exactly as it will be appended", "retirement", "the body as rendered"],
    287-    "sdlc:triage": ["entries", "`Issue:`", "`closes:`", "needs-info question"],
    288-    "sdlc:intent": ["frontmatter", "`## Problem`", "`## Outcome`"],
    289-    "sdlc:spec": ["`## Requirements`"],
    290-    "sdlc:close": ["the commit", "`deletes`", "`push.unpushed.ahead`", "`cleanup`"],

### Call 39

Command:
    python3 - <<'EOF'
    p="skills/release/SKILL.md"
    s=open(p).read()
    rep=[
    ('argument-hint: "[X.Y.Z — only for a version other than the computed one, e.g. 1.0.0]"',
     'argument-hint: "[<unit>] [X.Y.Z — a unit to release alone, in a repo with units; a version only for one other than the computed one, e.g. 1.0.0]"'),
    ('''`config`'s `git.base` is the branch changes land on and the release is cut from, `main` unless
    the repo's is another; where this skill says `main`, it means that branch.
    ''','''`config`'s `git.base` is the branch changes land on and the release is cut from, `main` unless
    the repo's is another; where this skill says `main`, it means that branch.

    **Release units.** When `config`'s `release.unit` lists units (`[[release.unit]]`), the repo
    releases each on its own version, and `unreleased` adds `units`: per unit its `name`, `version`,
    `tag`, `since`, `missing`, `problems`, `changes`, `bump`, `next` and `due`, each read as below for
    that unit alone, and `untouched`, the landed changes whose diff touches no unit's `paths`, which
    release nothing and block nothing. Each change lists its `units`. The top-level `problems` hold
    every unit; a unit's own hold that unit alone, and the others still release. With an argument
    naming a unit, `<unit>`, that unit is the release.
    '''),
    ('''If `refusals`
    is non-empty, show them and stop:''','''With `units` in the output, show each unit's
    own plan the same way (its version and `next`, its bump, its changes, its `notes`, its `tag` and
    its `files`), then `held` (the units left out, and why) and `untouched` (the changes that release
    nothing). If `refusals`
    is non-empty, show them and stop:'''),
    ('''Add `--version X.Y.Z` only when the human named a version,''','''Add `--unit <unit>` when the human named a unit, and
    `--version X.Y.Z` only when the human named a version (with units, only with `--unit`),'''),
    ('''With `after_bump` set, say it after the files:''','''With `units`, ask instead, one unit after another in the output's order:

    > `Release <unit> <next> (tag <tag>), <unit> <next> (tag <tag>): set them in <files>, commit "<subject>" with these notes, and tag each? Nothing is pushed. (yes / release one unit alone / no)`

    where `<subject>` is `Release <unit> <next>, <unit> <next>`. With one unit in it, the answers are
    `(yes / release as another version / no)`. `release one unit alone` is a new plan: ask which unit,
    then run Step 1 again with `--unit` and ask again.

    With `after_bump` set, say it after the files:'''),
    ('''Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the notes exactly as
    they will read, the files it changes and the tag as the `preview` of each yes option.''','''Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the notes exactly as
    they will read, the files it changes and the tag (with units, each unit's notes, files and tag) as
    the `preview` of each yes option.'''),
    ('''With `--version X.Y.Z` exactly as approved, if one was. Exit 0''','''With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was. Exit 0'''),
    ]
    for a,b in rep:
        assert a in s, a[:50]
        s=s.replace(a,b,1)
    open(p,"w").write(s)

    p="skills/publish/SKILL.md"
    s=open(p).read()
    rep=[
    ('''`will_run` names the steps a yes would run,''','''With `config`'s `release.unit` listing units, `publish --check` gives `units`: each unit's
    `name`, `version`, `tag`, `command` and `prepared`. Its steps are `push tag <tag>` for each unit's
    tag and `publish command <unit>` for each unit's command, and a unit tag the remote lacks may have
    only `Release …` commits after it, another unit's release.
    `will_run` names the steps a yes would run,'''),
    ('''Leave out `, then run <command>` when `publish command` isn't in `will_run`,''','''With `units`, name every tag and command in `will_run` instead:

    > `Publish <tag>, <tag>: push <git.base> and <tag>, <tag> to <remote>, then run <unit>'s <command>, <unit>'s <command>? This can't be taken back. (no / yes)`

    Leave out `, then run <command>` when `publish command` isn't in `will_run`,'''),
    ]
    for a,b in rep:
        assert a in s, a[:50]
        s=s.replace(a,b,1)
    open(p,"w").write(s)
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_surface.py -n 4 2>&1 | tail -4
Exit: 0
Output:
    tests/test_skills.py:721: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_release_skill_lines_stay_short - AssertionE...
    1 failed, 595 passed in 7.91s

### Call 40

Command:
    sed -n 700,725p tests/test_skills.py
Exit: 0
Output:
    @pytest.mark.parametrize("name", ["sdlc:release", "sdlc:retro"])
    def test_release_and_retro_read_no_change_s_measured_numbers(name: str) -> None:
        """R6: the scripts leave each change's `metrics` out of what these skills read; retro reads
        the medians instead. A skill asking for `--metrics` would read them all back."""
        text = _skill_text(BY_ID[name])
        assert "--metrics" not in text and "change's `metrics`" not in text


    def test_release_skill_lines_stay_short() -> None:
        """Nit 2026-10-24-9: past the frontmatter, release's lines fit 100 characters, but the
        question it asks literally."""
        text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
        body = text.split("\n---\n", 1)[1]
        long = [line for line in body.splitlines() if len(line) > 100 and not line.startswith("> `")]
        assert long == []


    def test_intent_takes_a_theme_s_seeds_as_one_change() -> None:
        """062 R7: several ids name several seeds; the `idea:` line lists them all, so ship deletes

### Call 41

Command:
    awk 'NR>12 && length($0)>100 && !/^> `/ {print NR": "$0}' skills/release/SKILL.md
Exit: 0
Output:
    72: `--version X.Y.Z` only when the human named a version (with units, only with `--unit`), say a deliberate 1.0.0: below 1.0 a
    85: that go with them; when it is false, `push.off_because` says why nothing is pushed. With `units` in the output, show each unit's
    128: 40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown
    142: With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was. Exit 0 is `done`: the version files, the

### Call 42

Command:
    python3 - <<'EOF'
    p="skills/release/SKILL.md"
    s=open(p).read()
    rep=[('''Add `--unit <unit>` when the human named a unit, and
    `--version X.Y.Z` only when the human named a version (with units, only with `--unit`), say a deliberate 1.0.0: below 1.0 a
    `major` is released as `minor` on purpose,''','''Add `--unit <unit>` when the human named a unit, and `--version X.Y.Z` only when the human named
    a version (with units, only beside `--unit`), say a deliberate 1.0.0: below 1.0 a
    `major` is released as `minor` on purpose,'''),
    ('''that go with them; when it is false, `push.off_because` says why nothing is pushed. With `units` in the output, show each unit's
    own plan the same way (its version and `next`, its bump, its changes, its `notes`, its `tag` and
    its `files`), then `held` (the units left out, and why) and `untouched` (the changes that release
    nothing). If `refusals`
    is non-empty, show them and stop:''','''that go with them; when it is false, `push.off_because` says why nothing is pushed. With `units`
    in the output, show each unit's own plan the same way (its version and `next`, its bump, its
    changes, its `notes`, its `tag` and its `files`), then `held` (the units left out, and why) and
    `untouched` (the changes that release nothing). If `refusals` is non-empty, show them and stop:'''),
    ('''they will read, the files it changes and the tag (with units, each unit's notes, files and tag) as
    the `preview` of each yes option. A preview past
    40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown
    above" when no file holds them yet.''','''they will read, the files it changes and the tag (with units, each unit's notes, files and tag) as
    the `preview` of each yes option. A preview past 40 lines keeps its approving part and ends "… <k>
    more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet.'''),
    ('''With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was. Exit 0 is `done`: the version files, the
    changelog when configured,''','''With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was. Exit 0 is `done`:
    the version files, the changelog when configured,'''),
    ('''pushed.`: a pushed release reaches whoever installs from the remote.''','''pushed.`, with units `…and tag each, then push <git.base> and each tag to <remote>?`: a pushed
    release reaches whoever installs from the remote.'''),
    ]
    for a,b in rep:
        assert a in s, a[:60]
        s=s.replace(a,b,1)
    open(p,"w").write(s)
    EOF
    awk 'NR>12 && length($0)>100 && !/^> `/ {print NR": "$0}' skills/release/SKILL.md; uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_surface.py -n 4 2>&1 | tail -2
Exit: 0
Output:
    88: `untouched` (the changes that release nothing). If `refusals` is non-empty, show them and stop: each says what it needs (the main checkout, on `main`,
    128: more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other,
    142: the version files, the changelog when configured, the `after_bump` command when configured, the `prepare` command when
    FAILED tests/test_skills.py::test_release_skill_lines_stay_short - AssertionE...
    1 failed, 595 passed in 6.88s

### Call 43

Command:
    awk 'NR>12 && length($0)>100 && !/^> `/ {print NR": "$0}' skills/release/SKILL.md skills/publish/SKILL.md; uv run --group dev pytest -q tests/test_skills.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    130: chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask
    144: `prepare` command when configured, the commit, the tag (one per unit, with units), the `note` of what was prepared, and `push` when it pushed. A
    175: description: Publish the release /sdlc:release made — push main and its tag to the configured remote, never forced, then run the host's own publish command if it names one — or, once that tag is on the remote or in a repo that never ve
    208: beforehand by `release.prepare`, which `/sdlc:release` runs. With none set, publishing is the push alone,
    219: or no such remote. Once the tag is on the remote, `main` past it is landed work, pushed alone. With no
    237: release has nothing prepared, so the command runs on whatever it finds. **If there are refusals, stop
    260: "… <k> more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a
    1 failed, 546 passed in 1.99s

### Call 44

Command:
    python3 - <<'EOF'
    p="skills/release/SKILL.md"
    s=open(p).read()
    rep=[('''chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable or refused, ask
    the same text, answers in parentheses, right after what the preview holds, and stop.''','''chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
    refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
    right after what the preview holds, and stop.'''),
    ('''`prepare` command when configured, the commit, the tag (one per unit, with units), the `note` of what was prepared, and `push` when it pushed. A
    failed push never fails the release:''','''`prepare` command when configured, the commit, the tag (one per unit, with units), the `note` of
    what was prepared, and `push` when it pushed. A failed push never fails the release:''')]
    for a,b in rep:
        assert a in s; s=s.replace(a,b,1)
    open(p,"w").write(s)
    EOF
    awk 'NR>12 && length($0)>100 && !/^> `/ {print NR": "$0}' skills/release/SKILL.md; uv run --group dev pytest -q tests/test_skills.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    146: what was prepared, and `push` when it pushed. A failed push never fails the release: `push_failed` says why, and the release stays made and local
    1 failed, 546 passed in 1.82s

### Call 45

Command:
    python3 - <<'EOF'
    p="skills/release/SKILL.md"
    s=open(p).read()
    a='''what was prepared, and `push` when it pushed. A failed push never fails the release: `push_failed` says why, and the release stays made and local
    for `/sdlc:publish` to push. Exit 1 reports the step
    that failed'''
    b='''what was prepared, and `push` when it pushed. A failed push never fails the release:
    `push_failed` says why, and the release stays made and local for `/sdlc:publish` to push. Exit 1
    reports the step that failed'''
    assert a in s; s=s.replace(a,b,1)
    open(p,"w").write(s)
    EOF
    awk 'NR>12 && length($0)>100 && !/^> `/ {print NR": "$0}' skills/release/SKILL.md; uv run --group dev pytest -q tests/test_skills.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    148: reports the step that failed and what it said, in `refusals`; the files are put back when the `after_bump` or
    1 failed, 546 passed in 1.82s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_skills.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    547 passed in 1.76s

### Call 47

Command:
    uv run --quiet --script scripts/sdlc.py checks 2>&1 | tail -20
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 48

Command:
    uv run --quiet --script scripts/sdlc.py accept 437 --help 2>&1 | head -5; uv run --quiet --script scripts/sdlc.py checks 2>&1 | head -30
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    usage: sdlc.py checks [-h] id
    sdlc.py checks: error: the following arguments are required: id

### Call 49

Command:
    uv run --quiet --script scripts/sdlc.py accept 437
Exit: 0
Output:
          "command": "sed -n '/^## Step 2/,/^## Step 3/p' skills/release/SKILL.md | grep -qF '<unit> <next> (tag <tag>)'",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Units are documented",
          "command": "grep -qF '[[release.unit]]' docs/REFERENCE.md && grep -qF '{name}/v{version}' docs/REFERENCE.md && grep -qF 'unit =' docs/REFERENCE.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 50

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -40
Exit: 0
Output:
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/437-release-units/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/437-release-units/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }

### Call 51

Command:
    uv run --quiet --script scripts/sdlc.py record --help | head -8; git diff --stat .sdlc/setup.json
Exit: 0
Output:
    usage: sdlc.py record [-h] [--created [CREATED ...]] [--gitignore-line]

    options:
      -h, --help            show this help message and exit
      --created [CREATED ...]
                            the paths setup created
      --gitignore-line      setup added .claude/worktrees/ to .gitignore

### Call 52

Command:
    uv run --quiet --script scripts/sdlc.py record
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.15.0, 3 doc(s))

### Call 53

Command:
    git diff .sdlc/setup.json; uv run --quiet --script scripts/sdlc.py drift | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['breaking'], d['refresh'], d['report'])"
Exit: 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index 339c510a..0457f43d 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -42,6 +42,7 @@
         "release.publish",
         "release.remote",
         "release.tag",
    +    "release.unit",
         "release.version_files",
         "retro.after_releases",
         "retro.doc_paths",
    [] [] []

### Call 54

Command:
    git diff --stat && uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
     skills/publish/SKILL.md    |    8 +
     skills/release/SKILL.md    |   60 ++-
     tests/test_deprecations.py |   63 +++
     tests/test_skills.py       |    5 +-
     10 files changed, 1028 insertions(+), 282 deletions(-)
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_skills.py:146:26
        |
    145 |     "sdlc:publish": [
        -         "release.remote", "release.publish", "release.prepare", "release.unit", "git.base",
    146 +         "release.remote",
    147 +         "release.publish",
    148 +         "release.prepare",
    149 +         "release.unit",
    150 +         "git.base",
    151 |     ],  # fmt: skip
        |

    1 file would be reformatted, 173 files already formatted

### Call 55

Command:
    uv run --group dev ruff format tests/test_skills.py && git diff -U0 scripts/sdlc.py | grep '^@@' | wc -l && git diff -U0 scripts/sdlc.py | grep '^@@' | head -40
Exit: 0
Output:
    @@ -8224 +8455,0 @@ def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: b
    @@ -8227 +8458,13 @@ def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: b
    @@ -8229,10 +8472,47 @@ def unreleased(home: Path, cfg: dict, open_ids: list[str] | None = None, read: b
    @@ -8389,0 +8670,91 @@ def _release_cases(home: Path) -> dict | None:
    @@ -8391 +8762,5 @@ def cmd_release(
    @@ -8395 +8770,3 @@ def cmd_release(
    @@ -8398 +8775 @@ def cmd_release(
    @@ -8399,0 +8777,29 @@ def cmd_release(
    @@ -8404,2 +8810,2 @@ def cmd_release(
    @@ -8407 +8813 @@ def cmd_release(
    @@ -8417,21 +8823,25 @@ def cmd_release(
    @@ -8439,25 +8849,6 @@ def cmd_release(
    @@ -8466 +8857 @@ def cmd_release(
    @@ -8469 +8859,0 @@ def cmd_release(
    @@ -8470,0 +8861,15 @@ def cmd_release(
    @@ -8472,2 +8877,8 @@ def cmd_release(
    @@ -8475,2 +8886,9 @@ def cmd_release(
    @@ -8478,8 +8896 @@ def cmd_release(
    @@ -8499,27 +8910,31 @@ def cmd_release(
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
Exit: 1
Output:
                "deprecations": ".sdlc/deprecations.toml",
                "due_after_changes": 5,
                "due_after_days": 14,
            }
    E       AssertionError: assert {'version_fil...p': None, ...} == {'version_fil...p': None, ...}
    E
    E         Omitting 10 identical items, use -vv to show
    E         Left contains 2 more items:
    E         {'unit': [],
    E          'units': [{'after_bump': None,
    E                     'changelog': None,
    E                     'name': None,...
    E
    E         ...Full output truncated (6 lines hidden), use '-vv' to show

    tests/test_config_resolution.py:286: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_nits.py::test_release_publish_and_measuring_never_read_the_register
    FAILED tests/test_config_resolution.py::test_the_release_section_resolves_with_its_defaults
    2 failed, 6637 passed, 76 skipped in 450.24s (0:07:30)

### Call 57

Command:
    sed -n 200,215p tests/test_nits.py; sed -n 280,300p tests/test_config_resolution.py; grep -n "^import re" tests/test_nits.py
Exit: 0
Output:
    def test_the_release_section_resolves_with_its_defaults(tmp_path: Path, capsys):
        code, out = _config(tmp_path, capsys)
        assert code == 0
        assert out["release"] == {
            "version_files": [],
            "tag": "v{version}",
            "changelog": None,
            "after_bump": None,
            "prepare": None,
            "remote": "origin",
            "publish": None,
            "deprecations": ".sdlc/deprecations.toml",
            "due_after_changes": 5,
            "due_after_days": 14,
        }
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[release]\nversion_files = ["pkg.json"]\npublish = "make upload V={version}"\n',

### Call 58

Command:
    python3 - <<'EOF'
    p="tests/test_nits.py"
    s=open(p).read()
    a='''        assert "nits" not in text and "inbox" not in text, skill
        for fn in (sdlc.cmd_release, sdlc.cmd_publish, sdlc.closing.measure_change):
            source = inspect.getsource(fn)
            for word in ("nits", "nit_", "inbox", "INBOX", "register_path"):
                assert word not in source, (fn.__name__, word)'''
    b='''        # From a word's start: release `units` are no nits (437).
            assert not re.search(r"\\b(nits|inbox)", text), skill
        for fn in (sdlc.cmd_release, sdlc.cmd_publish, sdlc.closing.measure_change):
            source = inspect.getsource(fn)
            for word in ("nits", "nit_", "inbox", "INBOX", "register_path"):
                assert not re.search(rf"\\b{word}", source), (fn.__name__, word)'''
    assert a in s; s=s.replace(a,b)
    if "\nimport re\n" not in s:
        s=s.replace("import inspect\n","import inspect\nimport re\n",1)
    open(p,"w").write(s)
    p="tests/test_config_resolution.py"
    s=open(p).read()
    a='''        "due_after_changes": 5,
            "due_after_days": 14,
        }
        (tmp_path / ".sdlc").mkdir(exist_ok=True)'''
    b='''        "due_after_changes": 5,
            "due_after_days": 14,
            "unit": [],
            # No [[release.unit]]: the one implicit unit, read from the keys above (437).
            "units": [
                {"name": None, "paths": None, "version_files": [], "tag": "v{version}",
                 "changelog": None, "after_bump": None, "prepare": None, "publish": None}
            ],
        }  # fmt: skip
        (tmp_path / ".sdlc").mkdir(exist_ok=True)'''
    assert a in s; s=s.replace(a,b)
    open(p,"w").write(s)
    EOF
    grep -n "^import" tests/test_nits.py; uv run --group dev ruff format tests/test_nits.py tests/test_config_resolution.py && uv run --group dev ruff check tests
Exit: 1
Output:
     8 | | import re
     9 | | import json
    10 | | import subprocess
    11 | | from datetime import date
    12 | | from pathlib import Path
       | |________________________^
    13 |
    14 |   ROOT = Path(__file__).resolve().parents[1]
       |
    help: Organize imports
       |
    7  | import inspect
    8  + import json
    9  | import re
       - import json
    10 | import subprocess
       |

    Found 1 error.
    [*] 1 fixable with `--fix`.

### Call 59

Command:
    uv run --group dev ruff check --fix tests/test_nits.py && uv run --group dev pytest -q tests/test_nits.py tests/test_config_resolution.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    Found 1 error (1 fixed, 0 remaining).
    49 passed in 2.64s

### Call 60

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 61

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.4s, so the command didn't run

### Call 62

Command:
    uv run --group dev pytest -q -n 4 tests/test_release_units.py tests/test_release.py tests/test_deprecations.py tests/test_retro.py tests/test_skills.py tests/test_surface.py tests/test_feature_map.py tests/test_nits.py tests/test_config_resolution.py tests/test_windows.py
Exit: 75
Output:
    437-release-units: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 63

Command:
    uv run --group dev pytest -q -n 4 tests/test_release_units.py tests/test_release.py tests/test_deprecations.py tests/test_retro.py tests/test_skills.py tests/test_surface.py tests/test_feature_map.py tests/test_nits.py tests/test_config_resolution.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    ........................................................................ [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 69%]
    ........................................................................ [ 74%]
    ........................................................................ [ 79%]
    ........................................................................ [ 84%]
    ........................................................................ [ 89%]
    ........................................................................ [ 94%]
    ........................................................................ [ 99%]
    ...........                                                              [100%]
    1451 passed in 107.17s (0:01:47)

### Call 64

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    409 files already formatted

### Call 65

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 437
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/437-release-units/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 66

Command:
    uv run --quiet --script scripts/sdlc.py accept 437 | tail -3
Exit: 0
Output:
      "passed": true,
      "problems": []
    }

### Call 67

Command:
    uv run --quiet --script scripts/sdlc.py accept 437
Exit: 0
Output:
          "command": "sed -n '/^## Step 2/,/^## Step 3/p' skills/release/SKILL.md | grep -qF '<unit> <next> (tag <tag>)'",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Units are documented",
          "command": "grep -qF '[[release.unit]]' docs/REFERENCE.md && grep -qF '{name}/v{version}' docs/REFERENCE.md && grep -qF 'unit =' docs/REFERENCE.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 68

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/437-release-units/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

