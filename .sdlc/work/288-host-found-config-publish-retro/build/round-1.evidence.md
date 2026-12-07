# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3fe5015a-2876-4c9d-b6c9-e346057a2078
Task: build

### Call 1

Command:
    ls .sdlc/work/288-host-found-config-publish-retro && cat .sdlc/work/288-host-found-config-publish-retro/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Moves O4:** the retrospective reads hosts' state truthfully, so direction isn't set on a
      version gap that isn't there.

    ## Approach

    - `scripts/retro.py`: in `hosts_figures()`, rename the figure to `setup_recorded` (the counts by
      recorded version) and drop `behind`, or replace it with how many hosts have setup drift pending
      where that can be read without running a host command; update the `hosts` rendering in the report
      and `skills/retro/SKILL.md`'s description of `hosts.versions`.
    - `scripts/sdlc.py`, `cmd_publish()`: with no `version_files`, skip the version, tag and command
      steps and take the existing push-only path for the base branch (`_push()` through the same plan,
      never forced); `--check`'s `will_run` names it. The publish skill's question already has its
      push-only form; check its description and REFERENCE.md's *Releases* still read true.
    - `scripts/sdlc.py`: add `"reviewed"` to `DOC_LISTS`.
    - Tests in `tests/test_retro.py` (or the hosts tests), `tests/test_release.py` (publish) and
      `tests/test_sdlc.py` (config).
    ?? .sdlc/work/288-host-found-config-publish-retro/
    384732f0 File 2026-12-07-11
    cf8b3afd File 2026-12-07-10
    a945d19e File 2026-12-07-9

### Call 2

Command:
    grep -n "DOC_LISTS\|def cmd_publish\|def hosts_figures\|behind\|setup_recorded\|def drift_pending\|def _publish" scripts/sdlc.py scripts/retro.py scripts/closing.py | head -50; grep -rn "behind\|hosts.versions\|versions" skills/retro/SKILL.md docs/REFERENCE.md | grep -i "host\|behind" | head
Exit: 0
Output:
    scripts/sdlc.py:10019:# refresh, behind its one WAIT.
    scripts/sdlc.py:10123:    of each default behind a host doc, as of now. Writes nothing else. Setup runs it after every
    scripts/sdlc.py:10509:def drift_pending(found: dict) -> bool:
    scripts/sdlc.py:11831:    if rec.get("behind"):
    scripts/sdlc.py:11832:        undone += f"  · behind {a.get('trunk')} by {rec['behind']}: /sdlc:ship brings it up to date"
    scripts/sdlc.py:11872:    """A shipped or dropped change's line, naming `/sdlc:close`: marked dropped, or behind the base
    scripts/sdlc.py:11875:    if not mark and rec.get("behind") and not rec.get("needs"):
    scripts/sdlc.py:11876:        mark = f"  (behind {a.get('trunk')} by {rec['behind']}: rebase and ship again)"
    scripts/sdlc.py:12055:    # Unconfigured, status shows only a count, so the intents behind it aren't read.
    scripts/sdlc.py:12068:        rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
    skills/retro/SKILL.md:70:  (the host with most closes, its medians by way), `versions` (and how many are `behind`) and
    skills/retro/SKILL.md:237:   doing several jobs, a boundary missing (something wired in where it should be behind an
    skills/retro/SKILL.md:239:   Each finding cites the `architecture` number behind it: a hotspot, a `co_change` pair, a
    skills/retro/SKILL.md:242:   is expected, not coupling. A finding with no number behind it says it rests on reading alone.
    skills/retro/SKILL.md:274:   changes that ran alongside others took longer), each with the `n` behind it, so a finding names
    skills/retro/SKILL.md:348:   A `vanished` seed is worth saying out loud: it left `inbox.md` with no change behind it and
    docs/REFERENCE.md:37:close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    docs/REFERENCE.md:144:  itself, leaving out the gate and the change's acceptance checks, each command behind the
    docs/REFERENCE.md:314:  template, behind its one approval, and you carry over only what you changed. `drift` then notes
    docs/REFERENCE.md:399:changed under them, and drafts the changes you haven't made yourself, behind its one approval.

### Call 3

Command:
    sed -n 4640,4790p scripts/retro.py && sed -n 60,80p skills/retro/SKILL.md && grep -n "hosts" docs/REFERENCE.md | head -20
Exit: 0
Output:
      one) and `unknown` (no `origin:` line, never read as `self`), with `n` the changes closed.
    - `hosts`: in the plugin's own repo alone, the counts from the other repos on this machine its
      gitignored host list names, apart from every other figure; `state` `unmeasured`, with its `why`,
      everywhere else and with no list. `read` (hosts `listed`, `read`, `unreadable` by reason,
      `unlisted`, the installed repos the list doesn't name, and the `note`), `window` and `all`
      (closed and dropped, `by_way`, `tiers`, `dropped_at`, `escapes`, `prompts`, `metrics`), `busiest`
      (the host with most closes, its medians by way), `versions` (and how many are `behind`) and
      `surface` (the plugin's names the hosts use). Never a host's name or path.
    - `process`: the report's figures, aggregates only. `window` (closed by tier, dropped, and how
      many were `measured`), `cycle` (per tier, median and longest `elapsed`, median `agent` and days
      open), `throughput` (closed per week by tier, by way of building in `ways` and by work class in
      `classes`), `lead` (per tier and way, and per way alone in `ways`), `time` (per tier, the median clocks; over the
      window, their sums and `agent_share`, agent against agent, response and away), `wip` (each
      change's span is its `Close` commit's time less its `elapsed`; how many ran at once, median and
      most), `capacity` (changes by how many ran at once, `1`, `2`, `3+`, each `n` and its medians),
      `rework` and `escapes`. The four timed views rest on `measured` alone, null with none: never
      read as zero. `report`: the path `retro-commit` writes them to, rendered from
    1621:without `{{hosts}}` renders as before.
    1623:`sdlc.py retro`'s `hosts` is `{"state": "unmeasured", "why": "read only in the plugin's own repo"}`
    1654:`hosts.read` (with `hosts.state`, or `hosts.why` when unmeasured), and

### Call 4

Command:
    grep -n "def read_host\|\"version\"\|setup.json\|SETUP_RECORD" scripts/retro.py | head; sed -n 10500,10530p scripts/sdlc.py; sed -n 1600,1670p docs/REFERENCE.md; grep -rn "behind\|versions" tests/test_hosts*.py tests/test_retro*.py 2>/dev/null | grep -v "behind_trunk" | head -20; ls tests | head -80
Exit: 0
Output:
    test_release.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py

### Call 5

Command:
    sed -n 4560,4600p scripts/retro.py; grep -n "version" docs/REFERENCE.md | sed -n 1,200p | grep -in "host" ; grep -rn "\"behind\"\|'behind'\|versions\]" tests/ | grep -v behind_trunk | head
Exit: 0
Output:
            "commands": dict(sorted(commands.items())),
            "keys": dict(sorted(keys.items())),
            "templates": dict(sorted(templates.items())),
        }


    def _when(text: str | None) -> datetime | None:
        try:
            return datetime.fromisoformat(text) if text else None
        except ValueError:
    tests/test_retro_hosts.py:373:    assert h["versions"]["behind"] == 1
    tests/test_sdlc.py:1274:    assert code == 0 and out["action"] == "current" and out["behind"] == 0
    tests/test_sdlc.py:1287:    assert code == 0 and out["action"] == "fast-forwarded" and out["behind"] == 1, out
    tests/test_sdlc.py:1596:    assert code == 0 and out["action"] == "fast-forwarded" and out["behind"] == 1, out
    tests/test_board.py:1986:    dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
    tests/test_factory_gate.py:561:    assert (code, out["state"], out["behind"]) == (0, "fast-forwarded", 2), out
    tests/test_factory_gate.py:569:    assert (code, out["state"], out["behind"]) == (0, "current", 0), out
    tests/test_factory_gate.py:580:    assert (code, out["state"], out["behind"]) == (0, "held", 1), out
    tests/test_factory_loop.py:140:    assert (out["base"], out["behind"]) == ("main", 2), out
    tests/test_factory_loop.py:144:    assert (out["base"], out["behind"]) == ("main", 0)

### Call 6

Command:
    sed -n 340,390p tests/test_retro_hosts.py; grep -n "behind this plugin\|setup last recorded\|versions" tests/*.py templates/*.md docs/*.md guide/*.md | grep -v "behind_trunk" | head
Exit: 0
Output:
    def test_older_trailers_are_unmeasured_not_zero(tmp_path: Path) -> None:
        """R8: a `Close` with no trailers counts in `closed` and as `unknown`, never in a median; an
        intent under the old `work/` is tier `unknown`."""
        b = _host_b(tmp_path)
        root = _own(tmp_path, f"{b}\n")
        a = _retro(root)["hosts"]["all"]
        assert a["closed"] == 3 and a["by_way"]["unknown"] == 1
        assert a["tiers"] == {"1": 2, "unknown": 1}
        assert a["metrics"]["captured"] == 2 and a["metrics"]["uncaptured"] == 1
        assert a["metrics"]["groups"]["tier 1, manual"]["median"]["stops"] == 13
    tests/test_deprecations.py:187:def test_overdue_and_due_compare_as_versions() -> None:
    tests/test_factory_gate.py:179:        f"node at {tmp_path}/.nvm/versions/node/bin/node\n"
    tests/test_prompts.py:251:def _rework_versions(c: Case) -> str:
    tests/test_prompts.py:256:def _review_versions(c: Case, role: str = "code", reviewers: tuple = ("code", "test")) -> str:
    tests/test_prompts.py:452:    "rework-versions": _rework_versions,
    tests/test_prompts.py:453:    "review-versions": _review_versions,
    tests/test_prompts.py:555:    "approved these versions in decisions.md",
    tests/test_prompts.py:753:# ---------------------------------------------------------------- the versions a person approved
    tests/test_prompts.py:781:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    tests/test_prompts.py:782:    """274 R5: each builder prompt of a run whose ledger approved versions lists them in id order

### Call 7

Command:
    sed -n 7230,7460p scripts/sdlc.py
Exit: 0
Output:
            report["done"].append(name)
        # So a second clone skips the upload. Not one of the steps: a refusal here leaves the release
        # published, so it is reported, never a failed publish.
        if report["command"] and _git(home, "rev-parse", "-q", "--verify", NOTES_REF) is not None:
            if _pushed(home, remote, NOTES_REF):
                report["skipped"].append("push notes (already done)")
            elif err := closing._push(home, remote, NOTES_REF):
                report["notes_push_failed"] = err
            else:
                report["done"].append("push notes")
        return emit(0)


    @command(
        "publish",
        "push main and the release tag, then run release.publish",
        arg("--check", action="store_true", help="preconditions only, push nothing"),
    )
    def cli_publish(root: Path, home: Path, args) -> int:
        return cmd_publish(root, args.check)

### Call 8

Command:
    grep -n "version_files\|then /sdlc:release" tests/test_release.py tests/test_push.py | head -30; cat skills/publish/SKILL.md | head -80; grep -n "publish" docs/REFERENCE.md | head -30
Exit: 0
Output:
    64:publish = "npm publish"                     # optional: run by /sdlc:publish after the push, with no terminal and stdin closed; {version}, {tag}
    104:The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
    167:with it, close fast-forwards it, release tags it, close, release or publish pushes it, and
    202:can't be made, and `base`, `close`, `release`, `publish` and `retro-commit` too. `status`,
    976:parentheses is the question and each answer in them an option, in order (publish's put `no`
    1049:  own push (`[git] push`, on by default with GitHub), `/sdlc:publish`, a push of your own, or a
    1186:`release.prepare` if set: a build of what publish will upload, which must change no tracked file
    1189:published, `git tag -d <tag> && git reset --keep HEAD~1` takes it back. `/sdlc:publish`, behind an approval
    1190:of its own, pushes `main` and the tag release didn't, never forced, and runs `release.publish` if the repo has
    1191:one, showing at that approval what `release.prepare` built. Every command release and publish
    1192:run (`after_bump`, `prepare`, `publish`) runs non-interactively, with no terminal, stdin closed
    1194:flag, or build in `prepare` and keep `publish` to the upload. Once the tag is on the remote,
    1195:publish pushes what landed on `main` since, alone. A repo without a tag for its current version
    1222:`publish = "gh release create {tag} --notes-from-tag"` makes a GitHub release that carries them.
    1224:`prepare = "git lfs push --dry-run origin {tag}"` lists the large files, and publish's approval
    1227:Publish marks a tag `published` in `refs/notes/sdlc` once `release.publish` succeeds, so a rerun
    1228:skips the upload. After that mark, publish pushes the notes ref to `release.remote`, never forced,
    1229:and reports it as `push notes`. Before its steps run, publish fetches the remote's notes into
    1231:clone already made. A refused notes push (`notes_push_failed`) doesn't fail the publish, but until
    1233:publish with this clone's notes alone. Without `release.publish`, no notes move.

### Call 9

Command:
    sed -n 1180,1200p docs/REFERENCE.md; grep -n "def _release_refusals" -A30 scripts/sdlc.py | head -40; grep -n "Unpushed" scripts/sdlc.py | head; sed -n 400,412p scripts/sdlc.py; grep -n "DOC_LISTS" scripts/*.py
Exit: 0
Output:
    6965-        return
    6966-    _git(home, "reset", "-q", "HEAD", "--", *paths)
    6967-    out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths) or ""
    6968-    if known := [p for p in out.split("\0") if p]:
    11997:        print(f"\n■ Unpushed: {unpushed_line(up)}  /sdlc:publish")
        "findings.md",
        "retro.md",
        "changelog.md",
    )
    # The [docs] keys that hold a list of paths.
    DOC_LISTS = ("read_before_design", "context")
    # Every key, in any section, that holds a list of paths, or of commands, rather than a string.
    COMMAND_LISTS = ("evidence", "indicators", "test_times")
    REVIEW_LISTS = ("sensitive", "irreversible")
    KIND_LISTS = ("test_paths", "doc_paths")
    LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)
    # Every key that holds a whole number, with its least value where that isn't 0.
    INT_KEYS = (
    scripts/sdlc.py:405:DOC_LISTS = ("read_before_design", "context")
    scripts/sdlc.py:410:LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)

### Call 10

Command:
    grep -n "\"reviewed\"\|'reviewed'\|reviewed =\|\[\"reviewed\"\]\|docs.reviewed" scripts/*.py docs/REFERENCE.md | head -20; grep -n "LIST_KEYS\|DOC_LISTS" scripts/sdlc.py
Exit: 0
Output:
    scripts/factory_records.py:435:    reviewed = [
    scripts/retro.py:1918:            f"\n\nLanding catches: {catches['caught']} of {catches['reviewed']} factory-reviewed "
    scripts/retro.py:4291:    reviewed = caught = 0
    scripts/retro.py:4303:    return {"caught": caught, "reviewed": reviewed}
    docs/REFERENCE.md:47:reviewed = ["site/"]                        # unset by default: further docs the docs review reads
    docs/REFERENCE.md:155:- **`docs`**: the diff touches a doc `docs.context` or `docs.reviewed` lists on the base branch, a
    docs/REFERENCE.md:358:**`docs.reviewed`** lists further docs the docs review reads for what a diff made false, beside
    scripts/sdlc.py:270:        "reviewed": [],
    scripts/sdlc.py:8849:    for key in ("context", "reviewed"):
    405:DOC_LISTS = ("read_before_design", "context")
    410:LIST_KEYS = (*DOC_LISTS, "version_files", *COMMAND_LISTS, *REVIEW_LISTS, *KIND_LISTS)
    466:            elif key in LIST_KEYS:

### Call 11

Command:
    sed -n 440,520p scripts/sdlc.py; grep -n "def test.*config.*warn\|must be a string\|read_before_design" tests/test_sdlc.py tests/test_config_resolution.py | head
Exit: 0
Output:
            return None
        return cfg


    def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
        """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
        `docs.policy` (`chosen`). Every reader takes `cfg["docs"]`, so this is the one place it is
        decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
        `git.push`'s default, which follows the tracker."""
        agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
        if "policy" not in chosen and agents_only:
            cfg["docs"]["policy"] = "AGENTS.md"
        cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
    tests/test_config_resolution.py:117:        '[docs]\nread_before_design = ["docs/conventions.md"]\nexplore = "/db:explore"\n'
    tests/test_config_resolution.py:135:    assert out["docs"]["read_before_design"] == [
    tests/test_config_resolution.py:240:        '[docs]\nread_before_design = "docs/one.md"\n',
    tests/test_config_resolution.py:246:    assert "commands.scan must be a string" in out["warnings"]
    tests/test_config_resolution.py:248:    assert "docs.read_before_design must be a list of paths" in out["warnings"]
    tests/test_config_resolution.py:417:    assert "git.base must be a string" in out["warnings"]
    tests/test_sdlc.py:2164:def test_with_no_project_doc_config_has_no_fields_and_no_warning(tmp_path: Path, capsys) -> None:

### Call 12

Command:
    sed -n 520,560p scripts/sdlc.py; sed -n 8840,8856p scripts/sdlc.py; sed -n 100,140p tests/test_config_resolution.py; sed -n 230,250p tests/test_config_resolution.py
Exit: 0
Output:
            "rel": ".sdlc/work",
            "ignored": False,
            "register": str(tree / ".sdlc" / "work" / "inbox.md"),
        }


    def test_an_unknown_key_or_wrong_type_is_a_warning(tmp_path: Path, capsys):
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[commands]\nbuld = "make build"\nscan = 3\n[extras]\nx = 1\n'
            '[docs]\nread_before_design = "docs/one.md"\n',
            encoding="utf-8",
        )
        code, out = _config(tmp_path, capsys)
        assert code == 0
        assert "unknown key commands.buld" in out["warnings"]
        assert "commands.scan must be a string" in out["warnings"]
        assert "unknown section [extras]" in out["warnings"]
        assert "docs.read_before_design must be a list of paths" in out["warnings"]
        assert out["commands"]["build"] is None and out["commands"]["scan"] is None

### Call 13

Command:
    grep -n '"read_before_design"\|\["context"\]\|"exists": ' scripts/sdlc.py | head -20; ls .sdlc/templates 2>/dev/null; ls templates | grep plan; grep -n "^def _config\b\|^def _config(" -A8 tests/test_config_resolution.py
Exit: 0
Output:
    684:    docs["read_before_design"] = [
    685:        doc_path(root, "read_before_design", rel) for rel in cfg["docs"]["read_before_design"]
    688:    docs["context"] = [doc_path(root, "context", rel) for rel in cfg["docs"]["context"]]
    692:    for key in (*(k for k in DOC_FILES if k not in optional), "read_before_design"):
    1243:    out: dict = {"path": CHECKS, "exists": path.is_file(), "checks": [], "problems": []}
    1347:    out: dict = {"path": FINDINGS, "exists": path.is_file(), "entries": [], "open": [],
    6591:    out: dict = {"path": rel, "exists": False, "shims": [], "problems": []}
    9922:    context = [rel for rel in cfg["docs"]["context"] if (root / rel).is_file()]
    11611:    for rel in dict.fromkeys([cfg["docs"]["policy"], *cfg["docs"]["context"]]):
    11735:    for rel in cfg["docs"]["context"]:
    plan.md
    32:def _config(root: Path, capsys) -> tuple[int, dict]:
    33-    code = sdlc.cmd_config(root)
    34-    return code, json.loads(capsys.readouterr().out)
    35-
    36-
    37-def test_a_host_with_nothing_gets_null_commands_and_the_plugins_files(tmp_path: Path, capsys):
    38-    code, out = _config(tmp_path, capsys)
    39-    assert code == 0
    40-    assert out["config_file"] is None

### Call 14

Command:
    sed -n 670,700p scripts/sdlc.py; cat templates/plan.md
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

### Call 15

Command:
    sed -n 1,31p tests/test_config_resolution.py && sed -n 250,262p tests/test_config_resolution.py
Exit: 0
Output:
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()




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

### Call 16

Command:
    cat > /tmp/t288.py <<'EOF'


    def test_docs_reviewed_is_a_list_of_paths(tmp_path: Path, capsys):
        """288: `docs.reviewed` holds a list of paths, as REFERENCE.md documents it: no warning, and
        `config` and `load_config()` give the list back rather than the empty default."""
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        (tmp_path / ".sdlc" / "config.toml").write_text(
            '[docs]\nreviewed = ["docs/", "README.md"]\n', encoding="utf-8"
        )
        code, out = _config(tmp_path, capsys)
        assert code == 0
        assert not [w for w in out["warnings"] if "reviewed" in w], out["warnings"]
        assert out["docs"]["reviewed"] == ["docs/", "README.md"]
        cfg, warnings, _ = sdlc.load_config(tmp_path)
        assert cfg["docs"]["reviewed"] == ["docs/", "README.md"] and not warnings
    EOF
    python3 - <<'EOF'
    p='tests/test_config_resolution.py'
    s=open(p).read()
    anchor='\n\ndef test_the_release_section_resolves_with_its_defaults'
    s=s.replace(anchor, open('/tmp/t288.py').read().rstrip('\n')+'\n'+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths 2>&1 | tail -8
Exit: 0
Output:
    >       assert not [w for w in out["warnings"] if "reviewed" in w], out["warnings"]
    E       AssertionError: ['docs.reviewed must be a string', "docs.process: .sdlc/SDLC.md doesn't exist", "docs.policy: CLAUDE.md doesn't exist", 'git.base: no base branch: there is no main and origin/HEAD names none; set [git] base in .sdlc/
    E       assert not ['docs.reviewed must be a string']

    tests/test_config_resolution.py:261: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths
    1 failed in 17.43s

### Call 17

Command:
    python3 - <<'EOF'
    p='tests/test_config_resolution.py'
    s=open(p).read()
    s=s.replace('''    assert cfg["docs"]["reviewed"] == ["docs/", "README.md"] and not warnings''','''    assert cfg["docs"]["reviewed"] == ["docs/", "README.md"]
        assert not [w for w in warnings if "reviewed" in w]''')
    open(p,'w').write(s)
    p='scripts/sdlc.py'
    s=open(p).read()
    s=s.replace('DOC_LISTS = ("read_before_design", "context")','DOC_LISTS = ("read_before_design", "context", "reviewed")')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths
    1 failed in 4.09s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths 2>&1 | grep -E "^E" | head
Exit: 0
Output:
    E       KeyError: 'reviewed'

### Call 19

Command:
    grep -rn "docs.reviewed\|reviewed\`" skills agents plugins/factory/skills 2>/dev/null | head; sed -n 580,605p scripts/sdlc.py; sed -n 355,362p docs/REFERENCE.md
Exit: 0
Output:
            return {
                "path": guide,
                "exists": True,
                "source": "plugin",
                "layout": "answers",
                "guide": None,
            }
        found = {"path": rel, "exists": False, "source": "host"}
        return found | ({"layout": "answers", "guide": guide} if guide else {})


    def project_doc(root: Path, cfg: dict) -> tuple[dict[str, dict], list[str]]:
    commit, and lands in it. `sdlc.py context` does the listing, and flags their lines naming a path
    the diff deletes or renames.

    **`docs.reviewed`** lists further docs the docs review reads for what a diff made false, beside
    `docs.context`: a user guide, or a documentation site's source folder. An entry ending in `/`
    names every file under it; any other is a glob. Unset, the docs review reads `docs.context`
    alone. Both lists are read from the base branch's config, never the checkout's, so a change can't
    take its own docs out of review. The docs review is `sdlc:docs` at `/sdlc:ship` and the factory's

### Call 20

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................................                                         [100%]
    32 passed in 1.39s

### Call 21

Command:
    grep -rn 'set(out\["docs"\])\|out\["docs"\]) ==\|\["docs"\].keys' tests | head; sed -n 1,80p tests/test_release.py | grep -n "def \|^CONFIG\|import" ; grep -n "def test_publish" tests/test_release.py tests/test_push.py
Exit: 0
Output:
    11:import importlib.util
    12:import json
    13:import subprocess
    14:from datetime import date
    15:from pathlib import Path
    17:import pytest
    22:def _load():
    23:    spec = importlib.util.spec_from_file_location("sdlc_release", ROOT / "scripts" / "sdlc.py")
    24:    mod = importlib.util.module_from_spec(spec)
    33:CONFIG = '[release]\nversion_files = ["pkg.json", "pyproject.toml"]\n'
    53:def _git(root: Path, *args: str) -> str:
    60:def _repo(tmp_path: Path, version: str = "0.4.2", config: str = CONFIG, tag: bool = True) -> Path:
    75:def _ship(root: Path, name: str, impact: str | None = "patch", title: str = "") -> None:
    tests/test_push.py:273:def test_publish_pushes_main_alone_once_the_tag_is_out(tmp_path, capsys) -> None:
    tests/test_release.py:588:def test_publish_pushes_main_then_the_tag_then_runs_the_command(tmp_path: Path, capsys) -> None:
    tests/test_release.py:638:def test_publish_refuses_when_main_has_moved_past_the_release(tmp_path: Path, capsys) -> None:
    tests/test_release.py:653:def test_publish_pushes_the_published_note(tmp_path: Path, capsys) -> None:
    tests/test_release.py:712:def test_publish_without_a_command_moves_no_notes(tmp_path: Path, capsys) -> None:
    tests/test_release.py:927:def test_publish_shows_what_release_prepared(tmp_path: Path, capsys) -> None:
    tests/test_release.py:943:def test_publish_with_nothing_prepared_says_none(tmp_path: Path, capsys) -> None:

### Call 22

Command:
    sed -n 53,100p tests/test_release.py; sed -n 560,660p tests/test_release.py; sed -n 200,320p tests/test_push.py
Exit: 0
Output:
        _landed(root, "002-keep-drafts", "Closes #5\nCloses #6")
        out = _status(root, capsys, monkeypatch)
        assert (
            "■ Unpushed: 2 closed changes not on origin/main, oldest 0d (3 commits); a push closes "
            "#4, #5, #6  /sdlc:publish"
        ) in out


    @pytest.mark.parametrize("config", ["[git]\nnudge_after_changes = 2\n",
                                        "[git]\nnudge_after_changes = 0\n"])  # fmt: skip
    def test_status_says_nothing_below_the_threshold(tmp_path, capsys, monkeypatch, config) -> None:
        root = _repo(tmp_path, config)
        _landed(root, "001-reopen-drafts")
        assert "Unpushed" not in _status(root, capsys, monkeypatch)


    def test_status_says_nothing_without_a_tracking_ref(tmp_path, capsys, monkeypatch) -> None:
        root = _repo(tmp_path, remote=False)
        _landed(root, "001-reopen-drafts")
        assert "Unpushed" not in _status(root, capsys, monkeypatch)

### Call 23

Command:
    sed -n 1,80p tests/test_push.py | grep -v "^$" | head -70; grep -n "def _landed\|def _status" -A18 tests/test_push.py | head -50
Exit: 0
Output:
    82-
    83:def _status(root: Path, capsys, monkeypatch) -> str:
    84-    monkeypatch.chdir(root)
    85-    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    86-    capsys.readouterr()
    87-    sdlc.main()
    88-    return capsys.readouterr().out
    89-
    90-
    91-PUSH_CLOSE = '[git]\npush = ["close"]\n'
    92-# GitHub as the tracker, for its `Closes #N` reader; nothing here closes or archives, so `gh`
    93-# never runs, and its default push is turned off where a test doesn't want one.
    94-GITHUB = '[archive]\ntarget = "github"\n'
    95-
    96-
    97-# ---------------------------------------------------------------- close
    98-
    99-
    100-def test_close_check_lists_what_the_push_would_send(tmp_path, capsys, monkeypatch) -> None:
    101-    root = _repo(tmp_path, PUSH_CLOSE)

### Call 24

Command:
    grep -rn "run /sdlc:release first\|then /sdlc:release" tests | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    cat > /tmp/t288b.py <<'EOF'


    def test_publish_without_version_files_pushes_the_base_alone(tmp_path, capsys) -> None:
        """288: a repo that never versions publishes the push of its base branch alone, never
        forced, so the command status's Unpushed line names works in every host."""
        root = _repo(tmp_path)
        code, out = _run(capsys, sdlc.cmd_publish, root, True)
        assert code == 0 and out["refusals"] == [] and out["will_run"] == [], "nothing to publish"
        _landed(root, "001-reopen-drafts")
        _landed(root, "002-keep-drafts")
        code, out = _run(capsys, sdlc.cmd_publish, root, True)
        assert code == 0 and out["refusals"] == [], out
        assert out["will_run"] == ["push main"] and out["unpushed"]["changes"] == 2
        assert (out["version"], out["tag"], out["command"]) == (None, None, None)
        assert _git(tmp_path / "remote.git", "rev-parse", "main") != _git(root, "rev-parse", "main")
        code, out = _run(capsys, sdlc.cmd_publish, root)
        assert code == 0 and out["done"] == ["push main"], out
        assert _git(tmp_path / "remote.git", "rev-parse", "main") == _git(root, "rev-parse", "main")


    def test_publish_with_version_files_still_refuses_without_a_tag(tmp_path, capsys) -> None:
        """288: the push-only path is for a repo with no version files alone; one that versions and
        has no tag for its version is still sent to /sdlc:release, and nothing is pushed."""
        root = _repo(tmp_path, RELEASE)
        (root / "pkg.json").write_text(PKG, encoding="utf-8")
        _git(root, "add", "pkg.json")
        _git(root, "commit", "-q", "-m", "pkg")
        _landed(root, "001-reopen-drafts")
        code, out = _run(capsys, sdlc.cmd_publish, root)
        assert code == 1 and "no tag v0.4.2: run /sdlc:release first" in out["refusals"], out
        assert _git(tmp_path / "remote.git", "rev-parse", "main") != _git(root, "rev-parse", "main")
    EOF
    python3 - <<'EOF'
    p='tests/test_push.py'
    s=open(p).read()
    anchor='\n\n# ---------------------------------------------------------------- status'
    s=s.replace(anchor, open('/tmp/t288b.py').read().rstrip('\n')+'\n'+anchor,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_push.py -k "version_files" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: nothing to publish
    E       assert (1 == 0)
    1 failed, 1 passed, 19 deselected in 0.31s

### Call 26

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    if not rel["version_files"]:
            refusals.append("set release.version_files in .sdlc/config.toml, then /sdlc:release")
            return emit(1)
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
        elif trunk and tagged != _git(home, "rev-parse", trunk) and not _pushed(home, remote, tag_ref):
            # Once the tag is on the remote, what follows it is landed work, pushed alone.
            refusals.append(
                f"{trunk} has moved past {tag}: publish a release before closing more changes onto "
                "it, or release again"
            )
        if _git(home, "remote", "get-url", remote) is None:
            refusals.append(f"no remote {remote!r}: set release.remote")
        if rel["publish"]:
    '''
    new='''    # A repo that never versions has no tag or command to publish: the push of the base branch
        # is all there is, the push a release's tag being out leaves alone.
        versioned = bool(rel["version_files"])
        tag = tag_ref = None
        if versioned:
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
        if versioned and rel["publish"]:
    '''
    assert old in s
    s=s.replace(old,new,1)
    old2='''    steps = [
            (f"push {trunk}", lambda: _pushed(home, remote, trunk_ref), push(trunk_ref)),
            ("push tag", lambda: _pushed(home, remote, tag_ref), push(tag_ref)),
            ("publish command", lambda: not report["command"] or published(), run_command),
        ]
    '''
    new2='''    steps = [(f"push {trunk}", lambda: _pushed(home, remote, trunk_ref), push(trunk_ref))]
        if versioned:
            steps += [
                ("push tag", lambda: _pushed(home, remote, tag_ref), push(tag_ref)),
                ("publish command", lambda: not report["command"] or published(), run_command),
            ]
    '''
    assert old2 in s
    s=s.replace(old2,new2,1)
    old3='''    release couldn't make. While the tag isn't, a base branch past it is refused. With a command,'''
    new3='''    release couldn't make. While the tag isn't, a base branch past it is refused. With no
        `release.version_files` there is no tag: the base branch is pushed alone. With a command,'''
    assert old3 in s
    s=s.replace(old3,new3,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_push.py tests/test_release.py 2>&1 | grep -E "^E  |passed|failed|FAILED" | head
Exit: 0
Output:
    110 passed in 28.55s

### Call 27

Command:
    grep -rn "then /sdlc:release\|no version_files\|without .version_files\|version_files. gets" scripts skills docs evals plugins/factory 2>/dev/null | head
Exit: 0
Output:
    docs/REFERENCE.md:1196:is told the `git tag -a` command that makes one; a repo with no `version_files` gets the listing

### Call 28

Command:
    python3 - <<'EOF'
    p='skills/publish/SKILL.md'
    s=open(p).read()
    old="or, once that tag is on the remote, push what has landed on main since, after one approval."
    new="or, once that tag is on the remote or in a repo that never versions, push what has landed on main since, after one approval."
    assert old in s; s=s.replace(old,new,1)
    old="Once the tag is on the remote, `main` past it is landed work, pushed alone.\n"
    new=("Once the tag is on the remote, `main` past it is landed work, pushed alone. With no\n"
         "`release.version_files` there is no version, tag or command (each null): `will_run` is at most\n"
         "`push <git.base>`, and the question is the push-only one below.\n")
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k publish 2>&1 | tail -1
Exit: 0
Output:
    16 passed, 497 deselected in 0.20s

### Call 29

Command:
    grep -n "^def test" tests/test_retro_hosts.py | head -40; grep -n "behind this plugin\|_hosts_text" tests/*.py | head
Exit: 0
Output:
    228:def test_the_host_list_format(tmp_path: Path) -> None:
    243:def test_a_host_repo_never_reads_hosts(tmp_path: Path, installs) -> None:
    254:def test_no_host_list_is_unmeasured(tmp_path: Path, monkeypatch, installs) -> None:
    268:def test_host_reads_are_log_and_show_only(tmp_path: Path, monkeypatch) -> None:
    289:def test_an_unreadable_host_is_counted_not_fatal(tmp_path: Path, monkeypatch, capsys) -> None:
    331:def test_two_fixture_hosts_give_known_counts(tmp_path: Path) -> None:
    381:def test_older_trailers_are_unmeasured_not_zero(tmp_path: Path) -> None:
    393:def test_an_empty_list_reads_no_host_and_shows_no_zero(tmp_path: Path) -> None:
    405:def test_no_host_name_or_path_reaches_the_output(tmp_path: Path) -> None:
    420:def test_the_last_guard_drops_a_name_the_filter_missed() -> None:
    429:def test_host_figures_never_move_this_repos_figures(tmp_path: Path) -> None:
    454:def test_an_excluded_host_is_never_read(tmp_path: Path) -> None:
    471:def test_discovery_counts_unlisted_installs(tmp_path: Path, monkeypatch) -> None:
    501:def test_hosts_command_prints_paths_and_writes_nothing(tmp_path: Path, monkeypatch, capsys):
    521:def test_hosts_command_outside_the_plugin_reads_nothing(tmp_path: Path, capsys, installs):
    529:def test_hosts_is_not_read_only() -> None:
    539:def test_the_report_has_a_hosts_section(tmp_path: Path) -> None:
    555:def test_a_template_without_hosts_renders_as_before(tmp_path: Path) -> None:
    586:def test_insight_bundles_carry_host_slices(tmp_path: Path) -> None:

### Call 30

Command:
    sed -n 539,556p tests/test_retro_hosts.py
Exit: 0
Output:
    def test_the_report_has_a_hosts_section(tmp_path: Path) -> None:
        """R11: the counts, the note and the tables in the plugin's own repo; one line elsewhere."""
        root, _, _ = _listed(tmp_path)
        text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], TODAY)
        section = text.split("## Hosts\n", 1)[1]
        assert "2 host repos read of 6 listed" in section
        assert "1 couldn't be read" in section and "0 installed repos not in the host list" in section
        assert sdlc.retro.HOST_NOTE in section
        assert "| By hand |" in section and "| Factory |" in section
        assert "Factory-built changes, all time: 1." in section
        assert "| 1.4.0 | 1 |" in section
        host = _repo(tmp_path / "a-host")
        text = sdlc.retro.retro_report(host, sdlc.load_config(host)[0], TODAY)
        assert text.split("## Hosts\n", 1)[1].strip() == sdlc.retro.HOSTS_ELSEWHERE


    def test_a_template_without_hosts_renders_as_before(tmp_path: Path) -> None:
        """R11: an override without `{{hosts}}` renders as it did, and `{{hosts}}` is no template

### Call 31

Command:
    python3 - <<'EOF'
    p='tests/test_retro_hosts.py'
    s=open(p).read()
    old='''    assert h["versions"]["hosts"] == {"1.4.0": 1, sdlc.plugin_version(): 1}
        assert h["versions"]["behind"] == 1
    '''
    new='''    # 288: the version setup last recorded, never the one a host runs, so no host is behind on it.
        assert h["versions"] == {"setup_recorded": {"1.4.0": 1, sdlc.plugin_version(): 1}}
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''    assert "| 1.4.0 | 1 |" in section
    '''
    new='''    assert "| 1.4.0 | 1 |" in section
        assert sdlc.retro.SETUP_RECORDED_NOTE in section and "behind" not in section
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro_hosts.py -k "known_counts or hosts_section" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: assert {'hosts': {'1..., 'behind': 1} == {'setup_recor... '1.13.0': 1}}
    E
    E         Left contains 2 more items:
    E         {'behind': 1, 'hosts': {'1.13.0': 1, '1.4.0': 1}}
    E         Right contains 1 more item:
    E         {'setup_recorded': {'1.13.0': 1, '1.4.0': 1}}
    E         Use -v to get more diff
    E       AttributeError: module 'sdlc_retro' has no attribute 'SETUP_RECORDED_NOTE'
    2 failed, 17 deselected in 2.27s

### Call 32

Command:
    grep -n "^HOST_NOTE" -A4 scripts/retro.py
Exit: 0
Output:
    4352:HOST_NOTE = (
    4353-    "The host repos on one machine: a sample of one person's, never pooled with this repo's "
    4354-    "figures."
    4355-)
    4356-# Why a listed host couldn't be read, each a fixed word (R5).

### Call 33

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    "figures."
    )
    # Why a listed host couldn't be read'''
    new='''    "figures."
    )
    # What `versions` counts (288): a host reading this plugin in place, or updated since, runs a
    # newer one than its record says, so no host is ever called behind on it.
    SETUP_RECORDED_NOTE = (
        "The version each host's setup last recorded, in its .sdlc/setup.json: not the version it "
        "runs."
    )
    # Why a listed host couldn't be read'''
    assert old in s; s=s.replace(old,new,1)
    old='''    busiest = max(hosts, key=lambda h: len(h["closed"]), default=None)
        current = sdlc.plugin_version() or ""

        def behind(v: str) -> bool:
            return bool(sdlc.SEMVER_RE.match(v) and sdlc.SEMVER_RE.match(current)
                        and sdlc._semver(v)[:2] < sdlc._semver(current)[:2])  # fmt: skip

    '''
    new='''    busiest = max(hosts, key=lambda h: len(h["closed"]), default=None)
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''        "versions": {
                "hosts": dict(sorted(Counter(h["version"] for h in hosts).items())),
                "behind": sum(1 for h in hosts if behind(h["version"])),
            },'''
    new='''        # What setup last recorded (`SETUP_RECORDED_NOTE`), never compared with this plugin's.
            "versions": {
                "setup_recorded": dict(sorted(Counter(h["version"] for h in hosts).items())),
            },'''
    assert old in s; s=s.replace(old,new,1)
    old='''    parts.append(_table(["Version", "Hosts"], [[k, n] for k, n in v["hosts"].items()])
                     + f"\\n\\n{v['behind']} behind this plugin's minor version.")  # fmt: skip'''
    new='''    parts.append(_table(["Setup last recorded at", "Hosts"],
                            [[k, n] for k, n in v["setup_recorded"].items()])
                     + f"\\n\\n{SETUP_RECORDED_NOTE}")  # fmt: skip'''
    assert old in s, 'text'; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro_hosts.py 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Output:
    19 passed in 13.68s

### Call 34

Command:
    grep -rn '\["versions"\]\|"behind"\|behind this plugin' scripts plugins/factory/scripts docs skills templates guide evals 2>/dev/null | grep -v "behind_trunk\|rec\[\"behind\"\]\|report\[\"behind\"\]\|\"behind\": None\|out\[\"behind\"\]" | head
Exit: 0
Output:
    scripts/retro.py:4763:    v = hosts["versions"]
    scripts/sdlc.py:11838:    if rec.get("behind"):
    scripts/sdlc.py:11882:    if not mark and rec.get("behind") and not rec.get("needs"):
    plugins/factory/scripts/factory.py:1461:    return {"base": base, "behind": int(count) if count and count.isdigit() else None}

### Call 35

Command:
    python3 - <<'EOF'
    p='skills/retro/SKILL.md'
    s=open(p).read()
    old="(the host with most closes, its medians by way), `versions` (and how many are `behind`) and\n  `surface`"
    new=("(the host with most closes, its medians by way), `versions` (`setup_recorded`: hosts by the\n"
         "  version their setup last recorded, never the version they run, so never read as a host\n"
         "  behind or due an update) and `surface`")
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    grep -n "version" docs/REFERENCE.md | sed -n 1,400p | grep -n "host list\|hosts'\|setup.json" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 36

Command:
    grep -n "host list" docs/REFERENCE.md docs/FEATURES.md docs/PROCESS.md | head; grep -n "it holds the counts from the listed" -A14 docs/REFERENCE.md
Exit: 0
Output:
    docs/REFERENCE.md:1625:in every repo but the plugin's own, which reads no other repo. There, with a host list (below),
    docs/REFERENCE.md:1627:is `unmeasured`, `why` `no host list`.
    1626:it holds the counts from the listed repos' history, apart from every other figure; with no list it
    1627-is `unmeasured`, `why` `no host list`.
    1628-
    1629-`sdlc.py retro`'s `scorecard` is that table: `rows`, each with its `pillar` (Speed, Quality,
    1630-Autonomy, Cost, Simplicity), `role` (`headline` or `guardrail`), `figure`, `unit`, `value`, `n`,
    1631-`last`, `trend` and `note`, and `since`. Each row's value is a figure another block already gives,
    1632-one row a way or tier present where that block gives it only that way: lead time's median by way,
    1633-rework links per closed change, the escape rate, the person's median response by tier, questions
    1634-answered per factory change, the escape rate by way, the median dollars per landed change by tier,
    1635-the surface's share used (the plugin's own repo alone), and the commits outside the loop, records
    1636-edited by hand and register entries restored. A null value reads `—`, with its block's most
    1637-counted `missing_because` reason (`none in the window` without one) as its note, never 0: the
    1638-person's response by `process.response`, a question answered per factory change `built by hand`,
    1639-the escape rate and lead time by way `no <way> change in the window`, the commits outside the
    1640-loop and records edited by hand `no commit on the base branch in the window`, and the entries

### Call 37

Command:
    grep -n "(below)" docs/REFERENCE.md | head -3; grep -n "hosts.local" docs/REFERENCE.md | head
Exit: 0
Output:
    712:`status` groups the open changes by the board's columns (below), in its order, by the same rule
    720:texts are the board's (below), read by the same rules: `fix:` and
    735:change as it stands (below), and, with no such reason and no decision line at all in its ledger,

### Call 38

Command:
    uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests && git status --short
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 146 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
     M docs/REFERENCE.md
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/publish/SKILL.md
     M skills/retro/SKILL.md
     M tests/test_config_resolution.py
     M tests/test_push.py
     M tests/test_retro_hosts.py
    ?? .sdlc/work/288-host-found-config-publish-retro/
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 39

Command:
    python3 - <<'EOF'
    p='.sdlc/work/288-host-found-config-publish-retro/plan.md'
    s=open(p).read()
    s=s.replace('''  for it (and `LIST_KEYS` with it). `cmd_publish()`''','''  for it (and `LIST_KEYS` with it), and `cmd_config()` gives `docs.reviewed` back as written
      (folders and globs, so no `exists` check). `cmd_publish()`''')
    s=s.replace("- `tests/test_retro_hosts.py`, `tests/test_release.py`, `tests/test_config_resolution.py`.",
    "- `tests/test_retro_hosts.py`, `tests/test_push.py` (publish: it holds the bare-remote helpers),\n  `tests/test_config_resolution.py`.")
    s=s.replace("""- Outcome "publish": `test_release.py::""","""- Outcome "publish": `test_push.py::""")
    s=s.replace("""- Outcome "docs.reviewed": `test_config_resolution.py::test_reviewed_is_a_list_of_paths`.""",
    """- Outcome "docs.reviewed": `test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths`.""")
    s=s.replace("""- Outcome "retro": `test_retro_hosts.py`'s full-figures test, its `versions` assertions, and the
      text's sentence.""","""- Outcome "retro": `test_retro_hosts.py::test_two_fixture_hosts_give_known_counts` (`versions`
      is `setup_recorded` alone, no `behind`) and `::test_the_report_has_a_hosts_section` (the note
      `SETUP_RECORDED_NOTE`, no "behind").""")
    open(p,'w').write(s)
    EOF
    grep -n "test_push\|test_docs_reviewed\|SETUP_RECORDED" .sdlc/work/288-host-found-config-publish-retro/plan.md
Exit: 0
Output:
    33:- `tests/test_retro_hosts.py`, `tests/test_push.py` (publish: it holds the bare-remote helpers),
    50:- Outcome "docs.reviewed": `test_config_resolution.py::test_docs_reviewed_is_a_list_of_paths`.
    51:- Outcome "publish": `test_push.py::test_publish_without_version_files_pushes_the_base_alone`
    55:  `SETUP_RECORDED_NOTE`, no "behind").

### Call 40

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py tests/test_push.py tests/test_retro_hosts.py tests/test_release.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 42%]
    ........................................................................ [ 53%]
    ........................................................................ [ 64%]
    ........................................................................ [ 74%]
    ........................................................................ [ 85%]
    ........................................................................ [ 96%]
    ..........................                                               [100%]
    674 passed in 45.27s

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 288
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/288-host-found-config-publish-retro/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

