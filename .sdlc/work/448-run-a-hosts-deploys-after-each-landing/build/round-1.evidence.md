# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e43b754-eb27-49ea-b027-f875176b28fa
Task: build

### Call 1

Command:
    ls .sdlc/work/448-run-a-hosts-deploys-after-each-landing/ && cat .sdlc/work/448-run-a-hosts-deploys-after-each-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    until something downstream fails (#446, 2026-12-18-17).

    The only host commands close runs today are `close_list` and `close_cleanup`
    (`scripts/closing.py`, `close_cleanup_runs`). Those are what a closed change left behind and how
    to remove it, not a deploy of what landed, and a landing train never runs a host command between
    one change's close and the next.

    A second gap is in the build, not the landing. A builder names a step only the person can do as
    a `- PERSON:` line, for example an admin-only deploy that creates the tables the host's slow
    check (`[commands] build`) reads. By design such a step stops nothing while building: the
    approver judges the rest as if it were done, and the landing's question shows it. When the step
    must happen before the slow gate, the change goes through every review round to READY and only
    fails at the train's `build` step on the tip, which stops the whole train. The builder knew, and
    said so, but nothing in the build asked the person in time.

    ## Outcome

    - A host can name a deploy command the landing runs from the main checkout after each change's
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/448-run-a-hosts-deploys-after-each-landing/intent.md; ls -R .sdlc/work/448-run-a-hosts-deploys-after-each-landing/runs; git status --short; git log --oneline -3
Exit: 0
Output:
    - ~~Does the deploy belong to `sdlc.py close` (run by hand closes too, behind close's question) or
      to the factory's train alone?~~ Resolved: in `sdlc.py close`, after the push and before the cleanup (spec R2).
    - ~~How does the host mark the "person's step owed" exit: a fixed exit code it names in config, as
      `[park] exit` does, or a line it prints?~~ Resolved: a last stdout line `SDLC-OWED: <command>` (spec R4).
    - ~~How does a builder mark a `- PERSON:` step as needed before the slow gate: a prefix on the
      line, or a line of its own?~~ Resolved: a `[before build]` marker inside `- PERSON:` (spec R15).
    - ~~What does autopilot do at an owed deploy: stop the run, or land the rest and report it?~~
      Resolved: it ends the run (spec R14).
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/448-run-a-hosts-deploys-after-each-landing/
    c434d591 File 2026-12-18-17
    7c065437 File 2026-12-18-16
    37143e97 Close 444-scratch-repos-survive-a-busy-machine

### Call 3

Command:
    cat .sdlc/work/448-run-a-hosts-deploys-after-each-landing/spec.md; echo ======; cat .sdlc/work/448-run-a-hosts-deploys-after-each-landing/plan.md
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
    wc -l scripts/*.py plugins/factory/scripts/*.py && ls tests | head -100 && echo $SDLC_CPUS
Exit: 75
Output:
    448-run-a-hosts-deploys-after-each-landing: the machine's slots stayed short for 300.6s, so the command didn't run

### Call 5

Command:
    wc -l scripts/*.py plugins/factory/scripts/*.py && ls tests && echo $SDLC_CPUS
Exit: 0
Output:
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_spawn_git.py
    test_stalled.py
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    1

### Call 6

Command:
    grep -n "^def \|^[A-Z_]* = \|cleanup" scripts/closing.py | head -200
Exit: 0
Output:
    1327:    # made: let go once the folder is removed, before the worktree, the push and the cleanup. A
    1362:        _step_cleanup(c)
    1366:def _step_merge(c: _Close) -> str | None:
    1370:def _step_verify(c: _Close) -> str | None:
    1388:def _step_measure(c: _Close) -> str | None:
    1403:def _step_archive(c: _Close) -> str | None:
    1419:def _step_remove_folder(c: _Close) -> str | None:
    1430:def _step_tell_issues(c: _Close) -> None:
    1443:def _step_record(c: _Close) -> str | None:
    1452:def _step_remove_worktree(c: _Close) -> str | None:
    1456:def _step_delete_branch(c: _Close) -> str | None:
    1475:def _step_push(c: _Close) -> None:
    1488:def _step_cleanup(c: _Close) -> None:
    1506:        c.report["cleanup_failed"] = err
    1508:        c.report["done"].append("cleanup")
    1511:def _reaches(main: Path, branch: str, start: str | None = None) -> dict | None:
    1528:def _ff_deletions(main: Path, tree: Path, trunk: str, branch: str) -> dict:
    1560:def _merged_scripts(main: Path, before: str | None, trunk: str) -> bool:
    1573:def _push(home: Path, remote: str, ref: str) -> str | None:
    1587:def _push_plan(home: Path, cfg: dict, point: str) -> dict:

### Call 7

Command:
    grep -n "close_cleanup\|CI_CACHE\|UPDATE_CACHE\b\|^READ_ONLY\|^ALLOW_RULES\|^READS_CONFIG\|^COMMANDS\b\|^CONFIG_KEYS\|def _git_common\|def git_common\|common_dir" scripts/sdlc.py | head -60
Exit: 0
Output:
    261:        # The command that removes it; {id}. Handed to the human, or, with close_cleanup_runs,
    263:        "close_cleanup": None,
    264:        "close_cleanup_runs": False,
    442:BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    613:    if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:
    614:        warnings.append("commands.close_cleanup_runs is on with no close_cleanup: nothing runs")
    1223:def git_common_dir(root: Path) -> Path | None:
    1238:    parent of the common dir (`git_common_dir()`) is the same answer from the main checkout and
    1241:    common = git_common_dir(root)
    4296:    common = git_common_dir(home)
    4321:    common = git_common_dir(home)
    4330:    common = git_common_dir(home)
    4421:    common = git_common_dir(home)
    4442:    common = git_common_dir(home)
    4487:    where = git_common_dir(home)
    4631:    where = git_common_dir(home)
    4721:    return git_common_dir(root)
    12003:# `preflight` keep the base's CI reading in `CI_CACHE`. One host command runs under them:
    12008:READ_ONLY = (
    12012:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]

### Call 8

Command:
    sed -n 80,130p scripts/sdlc.py && sed -n 245,300p scripts/sdlc.py && sed -n 4280,4340p scripts/sdlc.py && sed -n 11990,12020p scripts/sdlc.py && grep -n "READS_CONFIG" scripts/sdlc.py tests/*.py | head
Exit: 0
Output:
    # `preflight` runs a host's `[cases] scope` (313), offline and free by the host's contract, with no
    # prompt, from a fresh checkout of the base branch's tip (`_base_tree()`, 325), the change's
    # checkout passed as `{checkout}`, so the code it runs is the base branch's, never the change's;
    # its paid `run` runs only in `run-cases`, which keeps asking.
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    # The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    # it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    # grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.
    ASK_RULES = ["Bash(uv run --quiet --script */scripts/sdlc.py new *)"]
    SETTINGS = ".claude/settings.json"  # as git prints it, on every platform
    # Each person's own settings, which override the shared ones: read, never written.
    LOCAL_SETTINGS = ".claude/settings.local.json"
    # What `git.attribution = false` has setup write into the shared settings: the object form, an
    tests/test_skills.py:93:READS_CONFIG = {
    tests/test_skills.py:464:@pytest.mark.parametrize("name", sorted(READS_CONFIG))
    tests/test_skills.py:471:    for key in READS_CONFIG[name]:

### Call 9

Command:
    grep -n "CI_CACHE\|UPDATE_CACHE\|SHIP_MARKER =" scripts/*.py | head -30 && sed -n 85,130p tests/test_skills.py && sed -n 455,480p tests/test_skills.py
Exit: 0
Output:
        assert "/bin/python" not in text


    @pytest.mark.parametrize("name", sorted(READS_CONFIG))
    def test_skills_read_host_specifics_from_config(name: str) -> None:
        text = BY_ID[name].read_text(encoding="utf-8")
        script = SCRIPTS[name.split(":")[0]]
        assert f"{script} config" in text, f"{name}: run `{script} config` in Step 0"
        # A key read only in a step a side file holds is read all the same.
        text = _skill_text(BY_ID[name])
        for key in READS_CONFIG[name]:
            short = key.split(".", 1)[1]
            assert key in text or f"`{short}`" in text, f"{name}: never reads {key}"


    # Each skill that reads the process or review doc reads the plugin's guide with it: a host's doc
    # holds only its answers, so a reader of the host's doc alone misses the process itself.
    READS_GUIDE = {
        "sdlc:intent": ["docs.process.guide"],
        "sdlc:spec": ["docs.process.guide", "docs.review.guide"],

### Call 10

Command:
    sed -n 40,84p scripts/ci_reading.py && cat skills/close/SKILL.md | head -150 && ls skills/close
Exit: 0
Output:
       `ExitWorktree` with `action: "keep"` first, so the session is back in the main checkout before
       its worktree goes. Never `"remove"`: that deletes the branch whether or not it's merged. If it
       answers `No-op: there is no active EnterWorktree session`, the session came in by `cd` or
       started there: go on to 2, where exit 3 is that case.
    2. Run it from wherever the session now is:

       ```bash
       uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN>
       ```

       - Exit 0: merged, mirrored (`archive.location`), folder removed in the `Close` commit, worktree
         removed, branch deleted, and pushed when `push` is in `done`. For a dropped change: mirrored,
         recorded in the `Drop` commit, worktree removed, branch deleted, pushed the same way. A push
         the remote refused is `push_failed`, never a failed close: the change has landed.
       - Exit 3: landed and its folder removed, but the worktree was kept because this process runs
         inside it (a session that came in by `cd`, which `ExitWorktree` can't bring back). Say so;
         finish with `/sdlc:close NNN` from a session in the main checkout.
       - Exit 1: a step refused. Report `done` and `skipped` exactly as printed. A failed mirror stops
         before the folder is removed, and a rerun picks up where it stopped without posting anything
    SKILL.md

### Call 11

Command:
    grep -n "^def \|^@pytest\|^from\|^import\|^[A-Z_]* =" tests/test_cleanup.py | head -60 && sed -n 1,80p tests/test_cleanup.py
Exit: 75
Output:
    448-run-a-hosts-deploys-after-each-landing: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 12

Command:
    grep -n "def _ledger_dir\|def _checked_now\|def _config_at\|def names_change\|def _sh\b\|def _sh(\|def host_env\|^@command(\"drop\"\|^@command(\"inbox-commit\"\|^@command(\"record\"\|^HELP_ORDER" scripts/sdlc.py
Exit: 0
Output:
    138:HELP_ORDER = (
    677:def _config_at(home: Path, ref: str) -> dict | None:
    1141:def _sh(command: str) -> list[str]:
    1154:def host_env(
    1390:def names_change(name: str, ident: str) -> bool:
    4719:def _ledger_dir(root: Path) -> Path | None:
    13177:def _checked_now() -> str:

### Call 13

Command:
    sed -n 138,160p scripts/sdlc.py && sed -n 4700,4725p scripts/sdlc.py && sed -n 13170,13185p scripts/sdlc.py && grep -n '^@command(' scripts/sdlc.py | head -80
Exit: 0
Output:
    9703:@command(
    9717:@command(
    9726:@command(
    10619:@command(
    11070:@command("intake", "the open issues triage has to read, as JSON; writes nothing")
    11588:@command(
    11681:@command(
    11886:@command("mark-triaged", "label, comment on and relate each open issue the repo records, from main")
    11922:@command(
    12288:@command("readiness", "whether this repo is set up for the plugin, as JSON; writes nothing")
    12458:@command(
    12572:@command(
    13018:@command("drift", "what changed under this repo's setup since it ran, as JSON; writes nothing")
    13183:@command(
    13199:@command(
    13248:@command(
    13404:@command(
    13458:@command(
    13887:@command(
    14045:@command(

### Call 14

Command:
    sed -n 9655,9740p scripts/sdlc.py && sed -n 1386,1400p scripts/sdlc.py && sed -n 677,700p scripts/sdlc.py
Exit: 0
Output:
        if _git(home, "rev-parse", "--verify", "-q", ref) is None:
            return None
        cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
        text = _git(home, "show", f"{ref}:{HOST_DIR}/config.toml")
        if text is None:
            return cfg
        try:
            _apply_config(cfg, tomllib.loads(text))
        except tomllib.TOMLDecodeError:
            return None
        return cfg


    def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
        """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
        `docs.policy` (`chosen`). Every reader takes `cfg["docs"]`, so this is the one place it is
        decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
        `git.push`'s default, which follows the tracker."""
        agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
        if "policy" not in chosen and agents_only:

### Call 15

Command:
    grep -rln "close_cleanup_runs" --exclude-dir=.sdlc --exclude-dir=.git . ; grep -rn "close_cleanup_runs" defaults guide templates docs/REFERENCE.md | head; grep -n "_main_lock" scripts/sdlc.py | head -5
Exit: 0
Output:
    tests/test_cleanup.py
    tests/test_config_resolution.py
    tests/test_adoption.py
    tests/test_skills.py
    docs/REFERENCE.md
    scripts/closing.py
    scripts/sdlc.py
    skills/close/SKILL.md
    docs/REFERENCE.md:38:close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    docs/REFERENCE.md:128:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    docs/REFERENCE.md:137:With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    2882:    `_main_lock()`, which every worktree shares: a `mkdir` alone isn't one, since two sessions
    2886:    with closing._main_lock(home):
    10615:    with closing._main_lock(home):
    12568:    with closing._main_lock(home):

### Call 16

Command:
    grep -n "close_cleanup" tests/test_config_resolution.py tests/test_adoption.py && sed -n 20,60p docs/REFERENCE.md && sed -n 120,145p docs/REFERENCE.md
Exit: 0
Output:
    The commands `sdlc.py` runs itself (`release.after_bump`, `release.prepare`, `release.publish`,
    `retro.evidence`, `retro.indicators`, `retro.test_times`, a project field's `command` lookup,
    `archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and
    `cases.scope` and `cases.run`, from a checkout of the base branch) run as `sh -c "<command>"` from
    the repo root on every platform: `/bin/sh` on macOS and Linux, and on Windows the `sh` on `PATH`,
    Git for Windows', never `cmd.exe`. So one config means the same thing in every session, whichever
    shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host
    configures still run through Git for Windows' `sh`. With no `sh` on Windows the command is
    refused, saying so. Their output is read
    as UTF-8, with any byte that isn't UTF-8 replaced.

    With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    yes has `sdlc.py close` run it as its last step: after the merge, the `Close` (or `Drop`) commit,
    the worktree's and branch's removal and the push, for a shipped or a dropped change alike, whatever
    `close_list` found, with ten minutes to finish. Both keys are read from the base branch's config as
    it was before the merge, so a change that turns the switch on, or edits the command, takes effect
    from the next close. A cleanup that fails or times out is reported as `cleanup_failed` and handed to
    the human; the close has landed all the same, and won't run it again.

    A version line is `"version": "1.2.0"` (JSON) or `version = "1.2.0"` (TOML). A file with none,

### Call 17

Command:
    sed -n 25,55p tests/test_config_resolution.py && sed -n 170,190p tests/test_adoption.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-m", "init")
        if trunk != "main":
            _git(tmp_path, "init", "-q", "--bare", "-b", trunk, str(tmp_path / "remote.git"))
            _track(root, tmp_path / "remote.git", trunk)

        cfg = _run(root, "config")
        assert cfg.returncode == 0, cfg.stderr
        out = json.loads(cfg.stdout)
        assert out["config_file"] is None
        commands = dict(out["commands"])
        assert commands.pop("close_cleanup_runs") is False, "the one switch, off"
        assert all(v is None for v in commands.values())
        assert out["docs"]["review"]["source"] == "plugin"
        assert out["work"] == {
            "dir": str(root / ".sdlc" / "work"),
            "rel": ".sdlc/work",
            "ignored": False,
            "ignores": [],
            "register": str(root / ".sdlc" / "work" / "inbox.md"),
        }

### Call 18

Command:
    grep -n "^def test\|COMMANDS" tests/test_feature_map.py | head -40 && grep -n "^## \|^### " docs/FEATURES.md | head -80
Exit: 0
Output:
    135:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    151:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    166:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    175:def test_every_vocabulary_term_has_an_entry() -> None:
    304:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    338:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    359:def test_agents_md_fits_100_columns() -> None:
    365:def test_tell_and_amend_are_on_both_maps() -> None:
    376:def test_instruct_is_on_both_maps() -> None:
    52:## Vocabulary
    87:## Skills
    118:## Stages
    129:## Tiers
    135:## Impacts
    142:## Nits
    149:## Review passes
    162:## The board
    175:## Tracking documents
    190:## Trailers
    222:## The retro's figures

### Call 19

Command:
    sed -n 1,135p tests/test_feature_map.py && sed -n 1,51p docs/FEATURES.md && sed -n 360,400p tests/test_feature_map.py
Exit: 0
Output:
        """378 R16: the person's write mid-run, `tell`, and the spec's second fixed edit, `amend`,
        each have an entry in the feature map and a place on the process map."""
        entries = _entries()
        [build] = [ln for ln in _text(PROCESS).splitlines() if 'fbuild["/sdlc-factory:build' in ln]
        calls = build.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
        for term in ("tell", "amend"):
            assert term in entries, term
            assert term in calls, term


    def test_instruct_is_on_both_maps() -> None:
        """434 R15: the person's write about the queue, `instruct`, has an entry in the feature map,
        and a place on the process map among the calls of the build and land skills, which read it."""
        entries = _entries()
        assert "instruct" in entries
        lines = _text(PROCESS).splitlines()
        for skill in ('fbuild["/sdlc-factory:build', 'land["/sdlc-factory:land'):
            [line] = [ln for ln in lines if skill in ln]
            calls = line.split("calls: ", 1)[1].split("<br/>", 1)[0].split(", ")
            assert "instruct" in calls, skill

### Call 20

Command:
    grep -n "^## \|^### " docs/REFERENCE.md | head -60 && grep -n "push_failed" docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/land/*.md | head
Exit: 0
Output:
    22:## Configuration: `.sdlc/config.toml`
    150:### Your own skills' cases: `[cases]`
    185:### Risky paths: `[review]`
    224:### The base branch: `[git] base`
    269:### Whether the factory is enabled: `config`'s `factory`
    286:### The environment a host's command gets
    303:### The machine's share: `SDLC_CPUS`
    375:### A host resource the check waits on: the factory's `[park]`
    413:## The docs
    495:## Templates: `.sdlc/templates/`
    529:## After an update: refresh, reset, uninstall
    686:## `.sdlc/work/` and worktrees
    1282:## Numbering
    1307:## Trackers
    1365:## The project doc
    1394:## The product doc
    1432:## Releases
    1575:## Retrospectives
    2216:## Metrics
    docs/REFERENCE.md:1507:clone already made. A refused notes push (`notes_push_failed`) doesn't fail the publish, but until

### Call 21

Command:
    grep -n "unknown\|warnings" tests/test_config_resolution.py | head -10 && sed -n 1,24p tests/test_config_resolution.py && grep -n "def cmd_config" -A30 scripts/sdlc.py | grep -n "warn" 
Exit: 0
Output:
    import importlib.util
    import json
    import subprocess
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load():
        spec = importlib.util.spec_from_file_location(
            "sdlc_config_under_test", ROOT / "scripts" / "sdlc.py"
        )
        mod = importlib.util.module_from_spec(spec)
    4:862-    cfg, warnings, parsed = load_config(root)
    12:870-    # Not warned about: the defaults name two places a CLAUDE.md can be, and a repo has one.
    21:879-        warnings += [
    27:885-    warnings += problems

### Call 22

Command:
    sed -n 186,205p tests/test_config_resolution.py && grep -n "unknown key\|is not a key\|isn't a key\|unknown" scripts/sdlc.py | sed -n 1,10p
Exit: 0
Output:
        _, out = _config(tmp_path, capsys)
        assert out["metrics"]["transcripts"] is True and out["metrics"]["idle_minutes"] == 30
        assert out["metrics"]["stop_allowance"] == 1
        assert "metrics.stop_allowance must be a whole number, 0 or more" in out["warnings"]
        assert "metrics.transcripts must be true or false" in out["warnings"]
        assert "metrics.idle_minutes must be a whole number, 1 or more" in out["warnings"]


    def test_a_review_in_work_is_read_in_the_checkout_it_runs_in(tmp_path: Path, capsys):
        """.sdlc/work/ is committed, so a review kept there (the default until it moved to docs/) is in
    173:# unknown, never `self`.
    472:                warnings.append(f"release.unit {label}: unknown key {key}")
    602:    An unknown key is a warning rather than ignored: `buld = ...` would otherwise leave a host
    640:            warnings.append(f"unknown section [{section}]")
    644:                warnings.append(f"unknown key {section}.{key}")
    803:        f"docs.project: unknown field {k!r}; the fields are {', '.join(PROJECT_FIELDS)}"
    1553:    # Where its finding came from: one of `ORIGINS`, or unknown with no line.
    2139:    unknown there."""
    2514:    """Where a severity sorts: its place among the words, an unknown one last."""
    3403:    unknown = [n for n in names if n not in PROJECT_FIELDS]

### Call 23

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_config_resolution.py::test_land_deploy_is_a_known_key_unset_by_default "tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:close]" 2>&1 | tail -5
Exit: 0
Output:
    tests/test_skills.py:474: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_land_deploy_is_a_known_key_unset_by_default
    FAILED tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:close]
    2 failed in 33.40s

### Call 24

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_config_resolution.py::test_land_deploy_is_a_known_key_unset_by_default "tests/test_skills.py::test_skills_read_host_specifics_from_config[sdlc:close]" tests/test_config_resolution.py::test_a_host_with_nothing_gets_null_commands_and_the_plugins_files 2>&1 | tail -3
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.39s

### Call 25

Command:
    grep -n "pre-receive\|def cmd_drop\|def main_root\|def git_common_dir" tests/test_push.py scripts/sdlc.py | head && grep -n "portable" pyproject.toml
Exit: 0
Output:
    scripts/sdlc.py:1227:def git_common_dir(root: Path) -> Path | None:
    scripts/sdlc.py:1240:def main_root(root: Path) -> Path:
    scripts/sdlc.py:6440:def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    39:  "portable: must pass on Windows too; the Windows CI job runs only these",

### Call 26

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_deploy.py 2>&1 | tail -25
Exit: 0
Output:
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED: ./admin.sh 7   \r\n--want2]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED: ./a\r\nSDLC-OWED: ./b\r\n--want3]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED: ./admin.sh 7\nall done\n--want4]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0---want5]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[0-SDLC-OWED:   \n--want6]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[2-out\n-first\nlast \n\n-want7]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[2-out only\n--want8]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[1---want9]
    FAILED tests/test_deploy.py::test_the_owed_line_is_read_in_every_shape[1--xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
    FAILED tests/test_deploy.py::test_an_owed_deploy_lands_and_keeps_its_command
    FAILED tests/test_deploy.py::test_a_failed_deploy_never_runs_twice - Attribut...
    FAILED tests/test_deploy.py::test_a_hung_deploy_times_out_and_the_close_stands
    FAILED tests/test_deploy.py::test_a_refused_push_never_runs_the_deploy - Attr...
    FAILED tests/test_deploy.py::test_a_dropped_change_runs_no_deploy_and_is_never_refused
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[entry0-./admin.sh 9]
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[entry1-it broke]
    FAILED tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open[entry2-its close stopped before its deploy ran]
    FAILED tests/test_deploy.py::test_the_merge_checks_again_under_the_lock - Att...
    FAILED tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none
    24 failed in 1.13s

### Call 27

Command:
    sed -n 1,55p scripts/closing.py | grep -n "import\|annotations"
Exit: 0
Output:
    30:`LOCK_HELD_ENV`; `fcntl` and `msvcrt` are imported only inside the functions that need them.
    36:from __future__ import annotations
    38:import json
    39:import os
    40:import platform
    41:import re
    42:import subprocess
    43:import sys
    44:import threading
    45:from collections.abc import Iterator
    46:from contextlib import ExitStack, contextmanager, suppress
    47:from datetime import UTC, date, datetime, timedelta
    48:from datetime import time as dtime
    49:from pathlib import Path
    51:import frontmatter

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub("""        self.wipe: dict | None = None  # the cleanup plan
    """, """        self.wipe: dict | None = None  # the cleanup plan
            self.deploy: dict | None = None  # the deploy plan (448)
            self.unrecorded: str | None = None  # why its `pending` entry couldn't be written
    """)
    sub("""        names += ["cleanup"] if c.wipe and c.wipe["runs"] else []
    """, """        names += ["deploy"] if c.deploy else []
            names += ["cleanup"] if c.wipe and c.wipe["runs"] else []
    """)
    sub("""    if kind == "shipped" and not landed:
            report["refusals"] += _output_refusals(c)
    """, """    if kind == "shipped" and not landed:
            report["refusals"] += _output_refusals(c)
            # Another change's deploy still open holds every merge (448 R9), checked again under the
            # lock before the merge (`_step_merge()`). A drop lands nothing, so it is never held.
            report["refusals"] += _open_deploys(c)
    """)
    sub("""    if wipe := _cleanup_plan(at, cfg, branch.split("-")[0]):
            report["cleanup"] = c.wipe = wipe
    """, """    if wipe := _cleanup_plan(at, cfg, branch.split("-")[0]):
            report["cleanup"] = c.wipe = wipe
        # The deploy's config is the same `at`: a change never turns on its own (448 R3).
        if kind == "shipped" and (deploy := _deploy_plan(at, cfg, branch.split("-")[0])):
            report["deploy"] = c.deploy = deploy
    """)
    sub("""    if c.wipe and c.wipe["runs"]:
            _step_cleanup(c)
        return _emit(report, 0)


    def _step_merge(c: _Close) -> str | None:
        return sdlc._git_err(c.main, "merge", "--ff-only", "-q", c.branch)
    """, """    if c.deploy:
            _step_deploy(c)
        if c.wipe and c.wipe["runs"]:
            _step_cleanup(c)
        return _emit(report, 0)


    def _step_merge(c: _Close) -> str | None:
        # Under `_main_lock()`: a deploy another close recorded since `_close_refusals()` read it
        # still holds this merge (448 R9), since each close writes its `pending` under the same lock.
        if not c.landed and (held := _open_deploys(c)):
            return "; ".join(held)
        return sdlc._git_err(c.main, "merge", "--ff-only", "-q", c.branch)
    """)
    sub("""    trailers = c.captured + based + fixes + origin_trailer(c.main, c.branch)
        return _close_commit(c.main, c.branch, c.sha, where, trailers, closes, c.report)
    """, """    trailers = c.captured + based + fixes + origin_trailer(c.main, c.branch)
        folder = f"{sdlc.work_rel(c.main)}/{c.branch}"
        tracked = bool(sdlc._git(c.main, "ls-files", folder))
        err = _close_commit(c.main, c.branch, c.sha, where, trailers, closes, c.report)
        if err is None and tracked and c.deploy:
            # This run made the `Close` commit: the deploy is owed from now, inside the same hold of
            # `_main_lock()`, so a close that stops before it runs still leaves it seen (448 R8).
            entry = {"state": "pending", "command": c.deploy["command"], "at": sdlc._checked_now()}
            if c.unrecorded := sdlc._write_deploy_record(c.main, c.branch, entry):
                c.report["deploy_record_failed"] = c.unrecorded
        return err
    """)
    sub("""def _step_cleanup(c: _Close) -> None:""", """def _step_deploy(c: _Close) -> None:
        # Never a refusal, like the push and the cleanup: the change has landed. Run only while its
        # record says `pending`, so no rerun of close runs it twice (448 R5, R8); never after a push
        # that was refused (R6), nor with no `pending` entry written, both then owed.
        plan, report = c.deploy, c.report
        entry = sdlc.deploy_record(c.main).get(c.branch)
        owed = None
        if c.unrecorded:
            owed = "the deploy record couldn't be written"
        elif "push_failed" in report:
            owed = "the push was refused"
        elif plan.get("because"):
            owed = plan["because"]
        if owed:
            outcome = {"state": "owed", "command": plan["command"], "why": owed}
        elif not entry or entry.get("state") != "pending":
            # Done, or owed or failed, in an earlier close: never run again.
            report["deploy"] = {**plan, "ran": False, "why": "its record holds no pending deploy"}
            return
        else:
            outcome = _run_deploy(c.main, plan["command"])
        report["deploy"] = outcome
        if outcome["state"] == "done":
            report["done"].append("deploy")
        if c.unrecorded:
            return
        with _main_lock(c.main):
            kept = None if outcome["state"] == "done" else {**outcome, "at": sdlc._checked_now()}
            if err := sdlc._write_deploy_record(c.main, c.branch, kept):
                report["deploy_record_failed"] = err


    def _run_deploy(main: Path, command: str) -> dict:
        \"\"\"Run the host's deploy once from the main checkout and read its outcome
        (`deploy_outcome()`); a timeout or a command that can't start is `failed`.\"\"\"
        try:
            ran = subprocess.run(
                sdlc._sh(command), cwd=main, capture_output=True, encoding="utf-8",
                errors="replace", timeout=DEPLOY_TIMEOUT, stdin=subprocess.DEVNULL,
                env=sdlc.host_env(),
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return {"state": "failed", "exit": None, "line": f"timed out after {DEPLOY_TIMEOUT}s"}
        except OSError as e:
            return {"state": "failed", "exit": None, "line": f"didn't run: {e}"[:DEPLOY_LINE]}
        return deploy_outcome(ran.returncode, ran.stdout or "", ran.stderr or "")


    def _step_cleanup(c: _Close) -> None:""")
    p.write_text(t)
    EOF
    uv run --group dev ruff format scripts/closing.py scripts/sdlc.py tests/test_deploy.py && uv run --group dev pytest -q -p no:randomly tests/test_deploy.py 2>&1 | tail -25
Exit: 2
Output:
    error: Failed to parse scripts/closing.py:1496:12: Assignment expression target must be an identifier
    2 files reformatted

### Call 29

Command:
    uv run --group dev ruff format scripts/closing.py && uv run --group dev pytest -q -p no:randomly tests/test_deploy.py 2>&1 | tail -25
Exit: 0
Output:
    1 file reformatted
    ........................                                                 [100%]
    24 passed in 9.99s
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 30

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_cleanup.py tests/test_modules.py tests/test_windows.py tests/test_skills.py tests/test_surface.py tests/test_config_resolution.py 2>&1 | tail -15
Exit: 0
Output:
            core's own rules over the records stay in `sdlc.py`."""
            defined = _defined(_tree(RECORDS_PY))
            assert not RECORD_NAMES - defined, f"the module lacks {sorted(RECORD_NAMES - defined)}"
            for path in (SDLC_PY, CLOSING_PY, BOARD_PY, RETRO_PY):
                left = (RECORD_NAMES | OLD_NAMES) & _defined(_tree(path))
                left -= {name for script, name in UNRELATED if script == path.name}
    >           assert not left, f"{path.name} still defines {sorted(left)}"
    E           AssertionError: closing.py still defines ['OWED_RE']
    E           assert not {'OWED_RE'}

    tests/test_modules.py:1590: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    FAILED tests/test_modules.py::test_the_record_readers_live_in_factory_records
    2 failed, 1089 passed in 61.03s (0:01:01)

### Call 31

Command:
    grep -n "OWED_RE" scripts/closing.py && sed -i '' 's/\bOWED_RE\b/DEPLOY_OWED_RE/g' scripts/closing.py 2>/dev/null; grep -n "OWED_RE" scripts/closing.py; uv run --group dev pytest -q -p no:randomly "tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]" 2>&1 | grep -E "Error|assert" | head -10
Exit: 0
Output:
    1007:OWED_RE = re.compile(r"^SDLC-OWED:(.*)$")
    1018:    if lines and (m := OWED_RE.match(lines[-1])):
    1007:OWED_RE = re.compile(r"^SDLC-OWED:(.*)$")
    1018:    if lines and (m := OWED_RE.match(lines[-1])):
            assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    >       assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    E       AssertionError: only closing.py calls these; they should move: ['deploy_line']
    E       assert not ['deploy_line']
    tests/test_modules.py:766: AssertionError
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 32

Command:
    grep -n "■ Needs you\|def print_status\|def cli_status\|\"changes\": _stalled_changes" scripts/sdlc.py
Exit: 0
Output:
    13747:def print_status(a: dict) -> None:
    13941:    print(f"\n■ Needs you: {len(recs) + len(closing)}")
    13992:def cli_status(root: Path, home: Path, args) -> int:
    14016:                          "changes": _stalled_changes(root, home, a)}))  # fmt: skip

### Call 33

Command:
    cat >> tests/test_status.py <<'EOF'


    def _deploys(root: Path) -> None:
        """Two open deploys in the record: 290's owed, 291's failed."""
        record = {
            "290-open-two": {"state": "owed", "command": "./admin.sh 290", "at": "t"},
            "291-open-three": {"state": "failed", "exit": 2, "line": "it broke", "at": "t"},
        }
        path = root / ".git" / sdlc.DEPLOY_RECORD
        path.write_text(json.dumps(record), encoding="utf-8", newline="\n")


    def test_status_shows_each_open_deploy_under_needs_you(tmp_path, capsys, monkeypatch) -> None:
        """448 R11: each entry in the deploy record is a Needs you line with its change, its state,
        the command or the line, and the way on; `--json` carries them as `deploys`, [] with none."""
        root = _repo(tmp_path)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        assert data["deploys"] == []
        _deploys(root)
        before = _common(root)
        data = json.loads(_status(root, capsys, monkeypatch, "--json"))
        got = {d["change"]: d for d in data["deploys"]}
        assert list(got) == ["290-open-two", "291-open-three"]
        assert got["290-open-two"]["state"] == "owed"
        assert got["290-open-two"]["command"] == "./admin.sh 290"
        assert got["291-open-three"]["line"] == "it broke"
        out = _status(root, capsys, monkeypatch)
        needs = out.split("■ Needs you", 1)[1]
        owed = next(ln for ln in needs.splitlines() if "290-open-two" in ln)
        assert "owed" in owed and "./admin.sh 290" in owed and "sdlc.py deployed 290" in owed
        failed = next(ln for ln in needs.splitlines() if "291-open-three" in ln)
        assert "failed" in failed and "it broke" in failed and "sdlc.py deployed 291" in failed
        assert _common(root) == before, "status writes nothing to the git common dir"
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_status.py 2>&1 | tail -4
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing/tests/test_status.py:144: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_status.py::test_status_shows_each_open_deploy_under_needs_you
    1 failed, 2 passed in 0.80s

### Call 34

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''def cmd_deployed(root: Path, ident: str) -> int:''', '''def deploys_of(home: Path) -> list[dict]:
        """Every open deploy as `status` and the board show it (448 R11): `change`, its entry's
        fields but its time, and `line`'s wording as `said`, sorted by change. Writes nothing."""
        found = deploy_record(home)
        return [
            {"change": name, **{k: v for k, v in entry.items() if k != "at"},
             "said": deploy_line(name, entry)}
            for name, entry in sorted(found.items())
        ]  # fmt: skip


    def cmd_deployed(root: Path, ident: str) -> int:''')
    sub('''    recs, closing = states["needs-you"]
        print(f"\\n■ Needs you: {len(recs) + len(closing)}")
        if not recs and not closing:
            print("    nothing")
    ''', '''    recs, closing = states["needs-you"]
        # A landed change's open deploy (448 R11) is the person's too: no change, just its line.
        deploys = a.get("deploys") or []
        print(f"\\n■ Needs you: {len(recs) + len(closing) + len(deploys)}")
        if not recs and not closing and not deploys:
            print("    nothing")
        for d in deploys:
            print(f"  ⧗ {d['said']}")
    ''')
    sub('''                          "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a)}))  # fmt: skip''', '''                          "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a),
                              "deploys": deploys_of(home)}))  # fmt: skip''')
    sub('''    a["ready"] = ready_to_close(root) + held_by_rebase(home)
        # Unconfigured,''', '''    a["ready"] = ready_to_close(root) + held_by_rebase(home)
        a["deploys"] = deploys_of(home)
        # Unconfigured,''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_status.py "tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]" tests/test_modules.py::test_the_record_readers_live_in_factory_records 2>&1 | tail -4
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 2.56s

### Call 35

Command:
    sed -n 36,46p scripts/board.py && sed -n 160,178p scripts/board.py && grep -n "function seedCard" -A22 scripts/board.html && sed -n 825,870p scripts/board.html
Exit: 0
Output:
            h("span", { class: "count" }, n || "")),
          n ? [...seeds.map(seedCard), ...cards.map(card)] : h("div", { class: "empty" }, "nothing waiting here"));
      });
      $("board").replaceChildren(...cols);
      for (const d of $("board").querySelectorAll("details.fold")) d.open = unfolded.has(d.dataset.fold);
      if (heldFold && !open) {
        const back = document.querySelector(`details.fold[data-fold="${CSS.escape(heldFold.dataset.fold)}"] summary`);
        if (back) back.focus();
      }
      if (held && !open) {
        const back = document.querySelector(`[data-change="${CSS.escape(held)}"]`);
        if (back) back.focus();
      }
      const factory = st.changes.filter((c) => c.mode === "factory");
      const usd = factory.reduce((s, c) => s + (c.cost ? c.cost.usd : 0), 0);
      // A shipped or dropped change waits on close: no longer open, though its card stays.
      const openCount = st.changes.filter((c) => c.stage !== "shipped" && c.stage !== "dropped").length;
      $("totals").textContent = `${openCount} open · ${factory.length} by the factory` +
        (factory.length ? ` · $${usd.toFixed(2)} API-equivalent` : "");
    }

### Call 36

Command:
    sed -n 4760,4790p tests/test_board.py && sed -n 4467,4480p tests/test_board.py && sed -n 1351,1362p tests/test_board.py
Exit: 0
Output:
        header = page[page.index("<header>") : page.index("</header>")]
        assert re.search(r'<button[^>]*id="seeds"[^>]*type="button"', header), "the count's button"
        view = re.search(r"function seedsView\(reg\) \{(.*?)\n\}", script, re.S)
        assert view, "the view's builder"
        body = view.group(1)
        assert "reg.groups" in body and "g.waiting" in body and "reg.next" in body
        assert "reg.problem" in body and "g.command" in body
        row = re.search(r"function seedRow\(r, next\) \{(.*?)\n\}", script, re.S)
    def _page_parts() -> tuple[str, str]:
        """The served page's stylesheet, comments dropped, and its script."""
        page = (ROOT / "scripts" / "board.html").read_text(encoding="utf-8")
        css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
        script = re.search(r"<script>(.*?)</script>", page, re.S).group(1)
        return re.sub(r"/\*.*?\*/", "", css, flags=re.S), script


    @pytest.mark.portable
    def test_needs_you_comes_first_at_phone_width_and_nowhere_else() -> None:
        """099 (2026-11-17-24): below 760px the columns stack, and the one waiting on the person
        leads them in the DOM, so Tab and a screen reader meet it first, as the eye does; the desktop

### Call 37

Command:
    cat >> tests/test_board.py <<'EOF'


    def test_the_state_and_page_carry_each_open_deploy(repo: Path) -> None:
        """448 R11: `state()`'s `deploys` is `status`'s, read from the deploy record without writing
        it; the page builds a card for each under Needs you with `h()`, apart from the change cards,
        so no deploy enters `column()` or `needs_of()`."""
        assert board.state(repo)["deploys"] == []
        record = repo / ".git" / sdlc.DEPLOY_RECORD
        record.write_text(
            json.dumps({"290-open-two": {"state": "owed", "command": "./admin.sh 290", "at": "t"}}),
            encoding="utf-8",
        )
        before = record.read_bytes()
        st = board.state(repo)
        [d] = st["deploys"]
        assert (d["change"], d["state"], d["command"]) == ("290-open-two", "owed", "./admin.sh 290")
        assert "sdlc.py deployed 290" in d["said"]
        assert record.read_bytes() == before
        assert all(c["change"] != "290-open-two" for c in st["changes"])
        _, script = _page_parts()
        card = re.search(r"function deployCard\(d\) \{(.*?)\n\}", script, re.S)
        assert card, "the deploy card's builder"
        assert "h(" in card.group(1) and "innerHTML" not in card.group(1)
        assert "st.deploys" in script and 'col.key === "needs-you"' in script
    EOF
    grep -n '"change"\]' tests/test_board.py | head -3; uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_state_and_page_carry_each_open_deploy 2>&1 | tail -4
Exit: 0
Output:
    130:    return {c["change"]: c for c in board.state(root)["changes"]}
    677:    assert {c["change"]: c for c in st["changes"]}["016-draft-tags"]["progress"]["step"] == "review"
    1920:    cards = {c["change"]: c for c in st["changes"]}
    tests/test_board.py:4803: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_state_and_page_carry_each_open_deploy - ...
    1 failed in 0.76s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/board.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''        "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],
        }  # fmt: skip''', '''        "instructions": sdlc.instructions(home, trunk, _open_names(changes))[0],
            # Each landed change's open deploy (448 R11), as `status` lists them: a card under Needs
            # you, never a change, so it enters neither `column()` nor `needs_of()`.
            "deploys": sdlc.deploys_of(home),
        }  # fmt: skip''')
    sub('''lists them (`sdlc.instructions()`, 434): the supervisor ledger read, never locked or written.
    ''', '''lists them (`sdlc.instructions()`, 434): the supervisor ledger read, never locked or written.
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448):
    the deploy record read, never written, each a card the page puts under Needs you, never a change.
    ''')
    p.write_text(t)
    p = Path("scripts/board.html")
    t = p.read_text()
    sub('''// One seed in the register's view:''', '''// A landed change's open deploy (448 R11): the person runs what it says, then `sdlc.py deployed`.
    // Never a change card: it has no column of its own and nothing to open.
    function deployCard(d) {
      return h("div", { class: "card deploy", "data-deploy": d.change },
        h("div", { class: "card-top" },
          h("span", { class: "num" }, d.change),
          h("span", { class: "badge" }, `deploy ${d.state}`)),
        h("div", { class: "state" }, d.said));
    }

    // One seed in the register's view:''')
    sub('''  const key = JSON.stringify([NARROW.matches, st.changes, drafts, reg], shownAs);''',
        '''  const deploys = st.deploys || [];
      const key = JSON.stringify([NARROW.matches, st.changes, drafts, reg, deploys], shownAs);''')
    sub('''    const seeds = col.key === "designing" ? drafts : [];
        const n = cards.length + seeds.length;''', '''    const seeds = col.key === "designing" ? drafts : [];
        const owed = col.key === "needs-you" ? deploys : [];
        const n = cards.length + seeds.length + owed.length;''')
    sub('''      n ? [...seeds.map(seedCard), ...cards.map(card)] : h("div",''', '''      n ? [...owed.map(deployCard), ...seeds.map(seedCard), ...cards.map(card)] : h("div",''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_board.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_board.py:2205: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_render_key_holds_what_is_shown - Asserti...
    1 failed, 466 passed, 68 skipped in 96.30s (0:01:36)

### Call 39

Command:
    sed -n 2180,2210p tests/test_board.py
Exit: 0
Output:
        assert badge in body
        assert '"the approver escalated it to you"' in body and "waits on you: ${d.text}" in body
        for sink in ("innerHTML", "outerHTML", "insertAdjacentHTML"):
            assert sink not in page, sink
        assert '{ key: "needs-you", label: "Needs you", who: "what each card says it needs" }' in script


    @pytest.mark.portable
    def test_the_render_key_holds_what_is_shown() -> None:
        """R13 (2026-11-17-50): a poll rebuilds the board only when what a person sees changes, so
        the key holds seconds as the page renders them, never raw."""
        _, script = _page_parts()
        keys = re.findall(r"JSON\.stringify\(([^)]*\]?[^)]*)\)", script)
        # 287: the seed cards and the register are in the one key too.
        assert keys == ["[NARROW.matches, st.changes, drafts, reg], shownAs"], keys
        shown = re.search(r"function shownAs\(k, v\) \{(.*?)\n\}", script, re.S)
        assert shown, "the replacer"
        body = shown.group(1)
        assert re.search(r'k === "touched_ago"\) return ago\(v\)', body)
        assert re.search(r'k === "elapsed"\)[^\n]*dur\(v\)', body)

### Call 40

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_render_key_holds_what_is_shown tests/test_board.py::test_the_state_and_page_carry_each_open_deploy 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.87s

### Call 41

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing/plugins/factory/scripts && sed -n 885,895p landing.py && sed -n 1210,1240p landing.py && sed -n 1368,1440p landing.py
Exit: 0
Output:
                left_out.append({**entry, "excluded": excluded})
            elif len(batch) >= cfg["land"]["batch"]:
                over.append(r["change"])
            else:
                batch.append(entry)
        clear = bool(batch) and not any(c["signals"] for c in batch)
        trunk = factory._base(root)
        base = trunk or "the base branch"
        gated = bool(trunk) and factory._base_check(root, trunk) is not None
        question = land_question(batch, base, cfg["land"]["moves"], gated) if batch else None
        return factory.emit({
            "batch": batch, "excluded": left_out, "over_limit": over, "clear": clear,
            "question": question, "shown": land_shown(batch) if batch else None,
            "auto": cfg["land"]["auto"], "limit": cfg["land"]["batch"],
            "warnings": warnings,
        })  # fmt: skip


    # What a landing files and retires, held in the change's folder until `sdlc.py close` lands it
    # in the `Close` commit: copies of `sdlc.py`'s `ENTRIES` and `RETIRE_LINE_RE`, pinned by tests.

### Call 42

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && grep -rn "SIGNAL_KINDS" plugins/factory/scripts/*.py tests/*.py | head; grep -n "def land_signals" -A35 plugins/factory/scripts/landing.py | head -50
Exit: 0
Output:
    1100-    each hold autopilot recorded on it (`autopilot_holds()`), and a red CI on
    1101-    the base branch's tip (preflight's `ci`), and the changes its last landing review kept
    1102-    (`kept_at_landing()`, 311 R3), and a fix it carries from an earlier landing (`carried_fix()`,
    1103-    400 R3). The exclusions
    1104-    are an irreversible path the approver proposed no way back for, a bug it proposed that
    1105-    `bad_bugs()` refuses, and changes a landing review kept again after a fix (`_fix_tried()`).
    1106-    A nit to file is a signal, so no agent's nit is filed without the person's yes. `unreviewed` is
    1107-    `land_unreviewed()` as the caller read it at `stage: test`: paths, or None for no snapshot.
    1108-    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    1109-    the same order (216 R25). `behind` is how far the change's branch is behind the base branch
    1110-    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    1111-    commits or more (289 R1), never an exclusion: `train --begin` brings such a change up to date
    1112-    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    1113-    `[land] probe` runs once for the change when set (`run_probe()`, 365 R7): a refusal, or an
    1114-    answer it couldn't read, is a signal, never an exclusion (R8)."""
    1115-    signals, excluded = [], []
    1116-    kinds = [] if kinds is None else kinds
    1117-
    1118-    def add(kind: str, *texts: str) -> None:
    1119-        signals.extend(texts)

### Call 43

Command:
    sed -n 6576,6590p tests/test_land.py && sed -n 6855,6935p tests/test_land.py && grep -n "land_question(\|land_shown(" plugins/factory/scripts/*.py
Exit: 0
Output:
        assert refused["signal_kinds"][refused["signals"].index(said)] == "probe"
        plain = next(c for c in out["batch"] if c["change"].endswith("plain"))
        assert "probe" not in plain and "probe" not in plain["signal_kinds"], plain
        assert "Host's probe: the host's probe refuses it" in out["shown"]
        assert "its host probe's refusals approved as shown" in out["question"]
        assert factory.landing.SIGNAL_KINDS.index("probe") == (
            factory.landing.SIGNAL_KINDS.index("cases") + 1
        )


    @needs_uv
    def test_land_by_auto_refuses_what_the_probe_refuses_and_by_person_probes_nothing(
        tmp_path, capsys, monkeypatch
    ) -> None:
    plugins/factory/scripts/landing.py:752:def land_shown(batch: list[dict]) -> str:
    plugins/factory/scripts/landing.py:1263:def land_question(
    plugins/factory/scripts/landing.py:1375:    question to ask (`land_question()`), the text the dialog shows beside it
    plugins/factory/scripts/landing.py:1376:    (`land_shown()`), and `clear`: true when no change in it has a signal, so
    plugins/factory/scripts/landing.py:1430:    question = land_question(batch, base, cfg["land"]["moves"], gated) if batch else None
    plugins/factory/scripts/landing.py:1433:        "question": question, "shown": land_shown(batch) if batch else None,

### Call 44

Command:
    cat >> tests/test_land.py <<'EOF'


    # ---------------------------------------------------------------- the host's deploy (448)


    def _deploy_main(root: Path, command: str | None) -> None:
        """Commit `.sdlc/config.toml` on the base branch, naming `land_deploy` when `command` is set."""
        (root / ".sdlc").mkdir(exist_ok=True)
        text = f"[commands]\nland_deploy = '{command}'\n" if command else ""
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "--allow-empty", "-m", "config.toml")


    @needs_uv
    def test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """448 R12: with the base branch's `land_deploy` set, each change carries a `deploy` signal,
        the batch is never clear, the question names the command, and `shown` names it with the
        change's number; unset, the question and `shown` are as they were."""
        root = _repo(tmp_path)
        one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
        _deploy_main(root, None)
        _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert all("deploy" not in c["signal_kinds"] and "deploy" not in c for c in unset["batch"])
        assert "deploy" not in unset["question"] and "Deploy" not in unset["shown"]
        _deploy_main(root, "! make deploy {id}")
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert out["clear"] is False
        for c in out["batch"]:
            number = c["change"].split("-")[0]
            assert c["deploy"] == f"make deploy {number}"
            said = f"its deploy runs after its close: make deploy {number}"
            assert c["signal_kinds"][c["signals"].index(said)] == "deploy"
            assert f"Deploy after its close: make deploy {number}" in out["shown"]
        clause = (
            "each change's deploy (make deploy {id}) run from the main checkout after its close, "
            "in order, stopping at the first owed or failed"
        )
        assert clause in out["question"], out["question"]
        assert out["question"].replace(f", {clause}", "") == unset["question"]
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it 2>&1 | tail -4
Exit: 0
Output:
    tests/test_land.py:7105: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it
    1 failed in 2.64s

### Call 45

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it 2>&1 | grep -E "^E" | head -5; sed -n 1263,1352p plugins/factory/scripts/landing.py; sed -n 752,812p plugins/factory/scripts/landing.py
Exit: 0
Output:
                f"{u['text']} → {u['shown']}" if "shown" in u
                else f"{u['text']} → seed: {u['seed']}" if "seed" in u
                else f"{u['text']} → dropped: {u['dropped']}"
                for u in c["undone"]
            ]  # fmt: skip
            lines += listed("Undone notes", disposed)
            lines += listed("Assumed decisions to confirm", [_assumed_shown(d) for d in c["assumed"]])
            lines += listed("Settled by the approver",
                            [f"{d['id']}: {d['text']} ({d['reason']})"
                             for d in c.get("settled") or []])  # fmt: skip
            lines += listed("How to recover", c["recover"])
            lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
            if carried := c.get("carried"):
                lines.append(f"  Carried fix: {carried['ask']}: {carried['words']}")
            if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review (land-{kept['round']})", kept["lines"])
                lines.append(f"  Offered as the fix: {kept['offer']}")
            lines += listed("Escalated", c.get("escalations") or [])
            blocks.append("\n".join(lines))
        return "\n\n".join(blocks)

### Call 46

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''    "person", "cases", "probe", "nits", "held", "unread",
    )  # fmt: skip
    ''', '''    "person", "cases", "probe", "deploy", "nits", "held", "unread",
    )  # fmt: skip


    def base_deploy(root: Path) -> str | None:
        """The base branch's `[commands] land_deploy` (448 R12), its leading `!` dropped, `{id}` left
        in; None when unset or there is no base branch. Run by `sdlc.py close`, never by the factory:
        the landing only names it."""
        base = factory._base(root)
        command = factory._base_command(root, base, "land_deploy") if base else None
        return re.sub(r"^!\\s*", "", command) if command else None
    ''')
    sub('''            else f"the host's probe didn't read: {said}")  # fmt: skip
    ''', '''            else f"the host's probe didn't read: {said}")  # fmt: skip
        # Every change's deploy, which `sdlc.py close` runs after its close (448 R12): a signal, so a
        # batch that deploys never passes itself.
        if deploy := base_deploy(worktree):
            add("deploy", f"its deploy runs after its close: {_deploy_for(deploy, folder.name)}")
    ''')
    sub('''def land_question(
        batch: list[dict], base: str, moves: int | None = None, gated: bool = True
    ) -> str:''', '''def _deploy_for(command: str, change: str) -> str:
        """The base branch's deploy command as close runs it for `change`: `{id}` its number."""
        return command.replace("{id}", change.split("-")[0])


    def land_question(
        batch: list[dict],
        base: str,
        moves: int | None = None,
        gated: bool = True,
        deploy: str | None = None,
    ) -> str:''')
    sub('''    them. Without `gated` (a base branch naming no `[commands] check`), it says the tip is
        not gated, and why, in place of the gate's clause (217 R7)."""''', '''    them. Without `gated` (a base branch naming no `[commands] check`), it says the tip is
        not gated, and why, in place of the gate's clause (217 R7). With `deploy` (the base branch's
        `land_deploy`, `base_deploy()`), a clause names each change's deploy, run by its close (448
        R12)."""''')
    sub('''    if any(c["recover"] for c in batch):
            parts.append("with how to recover shown")
    ''', '''    if any(c["recover"] for c in batch):
            parts.append("with how to recover shown")
        if deploy:
            parts.append(f"each change's deploy ({deploy}) run from the main checkout after its "
                         "close, in order, stopping at the first owed or failed")  # fmt: skip
    ''')
    sub('''        if c.get("probe"):
                lines.append(f"  Host's probe: {c['probe']}")
    ''', '''        if c.get("probe"):
                lines.append(f"  Host's probe: {c['probe']}")
            if c.get("deploy"):
                lines.append(f"  Deploy after its close: {c['deploy']}")
    ''')
    sub('''        if "behind" in kinds:
                entry["behind"] = True
    ''', '''        if "behind" in kinds:
                entry["behind"] = True
            # Only with the base branch's `land_deploy` set (448 R12): the command its close runs.
            if "deploy" in kinds:
                entry["deploy"] = _deploy_for(base_deploy(worktree), r["change"])
    ''')
    sub('''    question = land_question(batch, base, cfg["land"]["moves"], gated) if batch else None''',
        '''    deploy = base_deploy(root)
        question = land_question(batch, base, cfg["land"]["moves"], gated, deploy) if batch else None''')
    p.write_text(t)
    EOF
    grep -n "^import re\|^import" plugins/factory/scripts/landing.py | head; uv run --group dev ruff format plugins/factory/scripts/landing.py; uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it 2>&1 | tail -3
Exit: 0
Output:
    42:import hashlib
    43:import json
    44:import os
    45:import re
    46:import shlex
    47:import shutil
    48:import subprocess
    49:import sys
    50:import tempfile
    51:import time
    1 file left unchanged
    .                                                                        [100%]
    1 passed in 1.98s

### Call 47

Command:
    grep -n "def _run_end\|def _run_steps\|RERUN =\|PUT_BACK =" plugins/factory/scripts/landing.py
Exit: 0
Output:
    4209:RERUN = "rerun /sdlc-factory:land"
    4212:PUT_BACK = "train --stop to put every change not landed back"
    4396:def _run_end(
    4473:def _run_steps(main: Path) -> int:

### Call 48

Command:
    grep -n "def cmd_land_close" plugins/factory/scripts/landing.py && grep -n "push_failed" plugins/factory/scripts/*.py
Exit: 0
Output:
    2465:def cmd_land_close(root: Path, ident: str) -> int:
    plugins/factory/scripts/landing.py:4527:                if result["argv"][-1] == "--close" and out.get("push_failed"):
    plugins/factory/scripts/landing.py:4531:                        "way_on": out["push_failed"],

### Call 49

Command:
    grep -n "sorted(out)\|set(out)\|\"released\", \"undos\"\|'undos'" tests/test_train.py | head; sed -n 450,530p tests/test_train.py; grep -n "def test_train_run_stops_at_a_failed_step" -A25 tests/test_train.py
Exit: 0
Output:
    2506-    assert factory.landing.PUT_BACK in out["stopped"]["way_on"], out
    2507-
    2508-
    2509-# Git's own words when another git process holds the index (268).
    2510-LOCKED = (
    2511-    "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\n"
    2512-    "Another git process seems to be running in this repository"
    2513-)
    2514-
    2515-
    2516-def _answers(monkeypatch, results: list[dict]) -> list:
    2517-    """Each group the loop runs answers the next of `results` (the last once they run out), its
    2518-    waits between tries skipped: the groups run, as `_stubbed_loop()` returns them."""
    2519-    answers, ran = iter(results), []
    2520-    monkeypatch.setattr(factory.landing, "LOCK_WAIT", 0)
    2521-
    2522-    def group(main: Path, members: list) -> list[dict]:
    2523-        ran.append(members)
    2524-        answer = {"code": 0, "said": "", "out": None, **next(answers, results[-1])}
    2525-        return [{"argv": argv, **answer} for argv, _ in members]

### Call 50

Command:
    grep -n "def _stubbed_loop\|def _step(" -A22 tests/test_train.py | head -60
Exit: 0
Output:
    2479-
    2480-@pytest.mark.portable
    2481-def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:
    2482-    """264 R9: a landing reading naming `reask` stops the loop, which runs nothing: no ejection
    2483-    and no agent. The stop names the change, each role and that a fresh session is a paid run,
    2484-    and its way on is `land-reask` for each role, then the landing again, or leaving it out."""
    2485-    verdict_ = {"round": 1, "reask": ["behaviour", "code"], "mend": [], "problems": ["x"]}
    2486-    code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("reask", verdict=verdict_))
    2487-    assert code == 1 and ran == [], out
    2488-    stopped = out["stopped"]
    2489-    assert stopped["next"] == "reask" and stopped["change"] == "002-bb", stopped
    2490-    assert "002-bb" in stopped["reason"] and "behaviour" in stopped["reason"], stopped
    2491-    assert "code" in stopped["reason"] and "paid" in stopped["reason"], stopped
    2492-    for role in ("behaviour", "code"):
    2493-        assert f"factory.py agent 002 --task land-reask --role {role}" in stopped["way_on"]
    2494-    assert "/sdlc-factory:land" in stopped["way_on"] and "leave 002 out" in stopped["way_on"]
    2495-    assert not out["ejected"], out
    2496-    assert "reask" not in factory.landing.RUN_STEPS and "reask" in factory.landing.RUN_STOPS
    2497-
    2498-

### Call 51

Command:
    cat >> tests/test_train.py <<'EOF'


    # ---------------------------------------------------------------- the host's deploy (448)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("deploy", "said", "way"),
        [
            ({"state": "owed", "command": "./admin.sh 2"}, "its deploy is owed: ./admin.sh 2",
             "run ./admin.sh 2"),
            ({"state": "failed", "exit": 4, "line": "it broke"}, "its deploy failed (exit 4): it broke",
             "fix its deploy and run it by hand"),
        ],
    )  # fmt: skip
    def test_train_run_stops_after_a_close_whose_deploy_is_open(
        tmp_path, capsys, monkeypatch, deploy, said, way
    ) -> None:
        """448 R13: a `land --close` whose `deploy` is owed or failed stops the loop with the change
        landed; the stop names the change and the command or the line, its way on is the command,
        `sdlc.py deployed`, then the landing again; and the exit JSON lists each close's deploy."""
        result = {"out": {"done": ["merge"], "deploy": deploy}}
        code, out, ran = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
        assert code == 1 and len(ran) == 1, out
        stopped = out["stopped"]
        assert (stopped["next"], stopped["change"]) == ("close", "002-bb"), stopped
        assert "002-bb landed" in stopped["reason"] and said in stopped["reason"], stopped
        assert way in stopped["way_on"] and "sdlc.py deployed 002" in stopped["way_on"], stopped
        assert stopped["way_on"].endswith(factory.landing.RERUN), stopped
        assert out["deploys"] == [{"change": "002-bb", **deploy}]


    @pytest.mark.portable
    def test_a_refused_push_and_an_owed_deploy_are_both_named(tmp_path, capsys, monkeypatch) -> None:
        """448 R13: with the push refused too, the stop names both."""
        deploy = {"state": "owed", "command": "make deploy 002", "why": "the push was refused"}
        result = {"out": {"done": ["merge"], "push_failed": "rejected", "deploy": deploy}}
        code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
        stopped = out["stopped"]
        assert code == 1 and "push was refused" in stopped["reason"], stopped
        assert "make deploy 002" in stopped["reason"], stopped
        assert "rejected" in stopped["way_on"] and "sdlc.py deployed 002" in stopped["way_on"]


    @pytest.mark.portable
    def test_a_done_deploy_never_stops_the_train(tmp_path, capsys, monkeypatch) -> None:
        result = {"out": {"done": ["merge", "deploy"], "deploy": {"state": "done"}}}
        code, out, _ = _stubbed_loop(tmp_path, capsys, monkeypatch, _step("close"), result)
        assert code == 0 and out["done"] is True, out
        assert out["deploys"] == [{"change": "002-bb", "state": "done"}]
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "deploy" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_is_open[deploy0-its deploy is owed: ./admin.sh 2-run ./admin.sh 2]
    FAILED tests/test_train.py::test_train_run_stops_after_a_close_whose_deploy_is_open[deploy1-its deploy failed (exit 4): it broke-fix its deploy and run it by hand]
    FAILED tests/test_train.py::test_a_refused_push_and_an_owed_deploy_are_both_named
    FAILED tests/test_train.py::test_a_done_deploy_never_stops_the_train - KeyErr...
    4 failed, 288 deselected in 0.95s

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''def _run_end(
        main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
        released: list[dict] | None = None,
    ) -> int:  # fmt: skip''', '''def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
        """The loop's stop after `land --close` of `name` (448 R13): its deploy owed or failed, its
        push refused, or both, with the change landed; None when neither. `sdlc.py close` ran the
        deploy and never runs it again, so the way on is the person's, then `deployed`."""
        deploy, push = out.get("deploy") or {}, out.get("push_failed")
        state = deploy.get("state")
        if state not in ("owed", "failed") and not push:
            return None
        number = name.split("-")[0]
        reasons, ways = [], []
        if push:
            reasons.append("its push was refused")
            ways.append(push)
        if state == "owed":
            reasons.append(f"its deploy is owed: {deploy.get('command')}")
            ways.append(f"run {deploy.get('command')}")
        elif state == "failed":
            code = f" (exit {deploy['exit']})" if deploy.get("exit") is not None else ""
            reasons.append(f"its deploy failed{code}: {deploy.get('line')}")
            ways.append("fix its deploy and run it by hand")
        if state in ("owed", "failed"):
            ways += [f"then sdlc.py deployed {number}", f"then {RERUN}"]
        return {
            "next": nxt, "change": name, "cause": None,
            "reason": f"{name} landed, but {' and '.join(reasons)}", "way_on": "; ".join(ways),
        }  # fmt: skip


    def _run_end(
        main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
        released: list[dict] | None = None, deploys: list[dict] | None = None,
    ) -> int:  # fmt: skip''')
    sub('''    made, `released`, each hold its closes released (303 R8), as `land --close` gave them, and
        `done` or `stopped`.''', '''    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
        `deploys`, each close's deploy as it reported it (448 R13), and `done` or `stopped`.''')
    sub('''    out = {**summary, "undos": undos, "released": released or []}''',
        '''    out = {**summary, "undos": undos, "released": released or [], "deploys": deploys or []}''')
    sub('''    released: dict[str, dict] = {}
        reading: dict = {}
        last = None

        def end(stopped: dict | None = None) -> int:
            return _run_end(main, reading, undos, stopped, list(released.values()))''', '''    released: dict[str, dict] = {}
        deploys: list[dict] = []
        reading: dict = {}
        last = None

        def end(stopped: dict | None = None) -> int:
            return _run_end(main, reading, undos, stopped, list(released.values()), deploys)''')
    sub('''                if result["argv"][-1] == "--close" and out.get("push_failed"):
                        return end({
                            "next": nxt, "change": name, "cause": None,
                            "reason": f"{name} landed, but its push was refused",
                            "way_on": out["push_failed"],
                        })  # fmt: skip''', '''                if result["argv"][-1] == "--close" and out.get("deploy"):
                        deploys.append({"change": name, **out["deploy"]})
                    # Landed, but its push was refused or its deploy is owed or failed: a stop, never
                    # an ejection or an undo; the next close would refuse anyway (448 R13).
                    if result["argv"][-1] == "--close" and (held := _deploy_stop(name, nxt, out)):
                        return end(held)''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/landing.py; uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "deploy or push" 2>&1 | tail -4
Exit: 0
Output:
    1 file left unchanged
    ......                                                                   [100%]
    6 passed, 286 deselected in 4.42s
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 53

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing/plugins/factory/scripts && sed -n 1320,1345p autopilot.py; sed -n 1504,1520p autopilot.py; sed -n 1596,1635p autopilot.py; sed -n 1805,1870p autopilot.py
Exit: 0
Output:
        land = factory.load_config(main)[0]["land"]
        warnings += [f"the direction doc: {p}" for p in direction["problems"]]
        if goal is None:
            warnings.append(NO_GOAL)
        elif not found:
            warnings.append(f"the goal {goal['arg']} has no candidate within the bounds")
        question = None if goal is None else preview_question(goal, bounds, cfg)
        if goal is None:
            said = ["- none: no milestone or theme has a candidate within the bounds"]
        else:
            serves = f", serving {', '.join(goal['serves'])}" if goal["serves"] else ""
            said = [
                f'- {goal["arg"]} "{goal["title"]}", {SOURCES[goal["source"]]}{serves}: '
                f"{len(found)} candidate{'s' if len(found) != 1 else ''} within the bounds"
            ]
        shown = [
            "Goal:", *said,
            *[f'- or {a["arg"]} "{a["title"]}" ({a["source"]}, {a["count"]} candidates)'
              for a in alts],
            "- another goal is a new --preview with --goal <it>, and this question asked again",

### Call 54

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && grep -n "def test_a_train_in_flight_is_cancelled_once_when_the_code_changes" -A40 tests/test_autopilot.py; grep -n "def test_the_skill_quotes_the_preview_question" -A20 tests/test_autopilot.py; grep -n "def test_land_batch_skips_a_current_pass" -A30 tests/test_autopilot.py
Exit: 0
Output:
    431-    )
    432-    batch = [{"change": n, "signal_kinds": [], "signals": []} for n in (passed, plain)]
    433-    outs = {"land-check": {"batch": batch}, "train": {"landed": [passed, plain]},
    434-            "accept": {"verdict": "PASS"}}  # fmt: skip
    435-    calls: list[list[str]] = []
    436-
    437-    def step(main, argv, cwd):
    438-        calls.append(list(argv))
    439-        return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}
    440-
    441-    monkeypatch.setattr(ap, "run_step", step)
    442-    got = ap.land_batch(tmp_path, state, [passed, plain])
    443-    assert [c for c in calls if c[0] == "accept"] == [["accept", "009"]], calls
    444-    assert got["held"] == {} and got["landed"] == [passed, plain]
    445-
    446-
    447-def test_autopilot_takes_precheck(tmp_path, capsys, monkeypatch) -> None:
    448-    """308 R10: `precheck`, which `verdicts` names before `handback`, is a step autopilot takes
    449-    with its one command, never a hold; the change then hands back and lands."""
    450-    assert ap.AUTOPILOT_STEPS["precheck"] == (("precheck", "{num}"),)

### Call 55

Command:
    sed -n 3148,3160p tests/test_autopilot.py; grep -n "def test_autopilot_preview_writes_nothing" -A30 tests/test_autopilot.py | head -40
Exit: 0
Output:
    603-    shown = out["shown"]
    604-    for said in (
    605-        "themes: drafts",
    606-        "$20.0",
    607-        "hours: 6.0",
    608-        "Tier 1 at most",
    609-        "parallel: 3",
    610-        "review debt limit 12",
    611-        "2026-11-21-1",
    612-        "never as yours",
    613-    ):
    614-        assert said in shown, said
    615-    assert "2026-11-21-2" not in shown, "outside the themes"
    616-    assert out["config"]["guards"] == [".sdlc/SDLC.md", ".sdlc/REVIEW.md"]
    617-    # 231 R5: with no doc, the theme the bounds hold is proposed, and the yes approves it.
    618-    assert out["goal"]["arg"] == "theme:drafts" and out["goal"]["source"] == "register", out
    619-    assert out["question"].startswith(
    620-        'Run autopilot toward theme:drafts "the drafts theme" (register) until $20.0'
    621-    ), out["question"]
    622-    assert shown.startswith("Goal:\n") and "theme:drafts" in shown.split("Bounds:")[0]

### Call 56

Command:
    grep -n "def _on_main" -A14 tests/test_autopilot.py
Exit: 0
Output:
    538:def _on_main(root: Path, text: str, name: str = "factory.toml") -> None:
    539-    _git(root, "checkout", "-q", "main")
    540-    (root / ".sdlc").mkdir(exist_ok=True)
    541-    (root / ".sdlc" / name).write_text(text, encoding="utf-8", newline="\n")
    542-    _git(root, "add", f".sdlc/{name}")
    543-    _git(root, "commit", "-q", "-m", name)
    544-    _git(root, "checkout", "-q", NAME)
    545-
    546-
    547-def _tree_state(root: Path) -> dict:
    548-    found = {}
    549-    for base in (root, _common(root)):
    550-        for p in sorted(base.rglob("*")):
    551-            # A lock's file is made by trying it (`O_CREAT`), as the train's are: never state.
    552-            if (

### Call 57

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    # ---------------------------------------------------------------- 448. the host's deploy


    def test_the_preview_question_names_the_deploy(tmp_path, capsys, fake_sdlc, no_env) -> None:
        """448 R14: with the base branch's `land_deploy` set, the question names the command its yes
        approves; unset, it is as it was."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        _, unset = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
        assert "deploy" not in unset["question"]
        _on_main(root, "[commands]\nland_deploy = '! make deploy {id}'\n", "config.toml")
        _, out = _run(capsys, ap.cmd_autopilot, root, "preview", None, ["drafts"], 20.0, 6.0, 1)
        clause = (
            ", each landed change's deploy (make deploy {id}) run from the main checkout after its "
            "close, the run ending at the first owed or failed"
        )
        assert clause in out["question"], out["question"]
        assert out["question"].replace(clause, "") == unset["question"]


    def test_land_batch_reads_a_deploy_stop(tmp_path, monkeypatch) -> None:
        """448 R14: a train stopped on a landed change's owed or failed deploy is a `deploy_stop`
        naming the change and the command or line, which `apply_landing()` keeps in the state; a
        stop on anything else is none."""
        name = "008-one"
        state = {"changes": {name: {"worktree": str(tmp_path)}}}
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        batch = [{"change": name, "signal_kinds": ["deploy"], "signals": ["x"]}]
        stopped = {"next": "close", "change": name, "reason": "008-one landed, but its deploy is owed"}
        deploys = [{"change": name, "state": "owed", "command": "./admin.sh 8"}]
        outs = {"land-check": {"batch": batch},
                "train": {"landed": [name], "stopped": stopped, "deploys": deploys}}  # fmt: skip

        def step(main, argv, cwd):
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [name])
        assert got["landed"] == [name] and "./admin.sh 8" in got["deploy_stop"], got
        assert name in got["deploy_stop"]
        ap.apply_landing(tmp_path, state, got)
        assert state["deploy_stop"] == got["deploy_stop"]
        assert ap.end_reason(state).endswith(got["deploy_stop"]) and "deploy" in ap.end_reason(state)
        outs["train"] = {"landed": [name], "deploys": [{"change": name, "state": "done"}]}
        assert "deploy_stop" not in ap.land_batch(tmp_path, state, [name])


    def test_a_deploy_stop_ends_the_run_and_begins_no_train_after(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """448 R14: a landing whose train stopped on a deploy ends the run once the steps in flight
        are done, its reason naming the deploy, and no train begins after it."""
        root, _ = _own_repo(tmp_path, monkeypatch)
        steps = Steps(root, monkeypatch, {S1: _draft("keep-drafts")}, [[S1], []])
        steps.items = SEEDS[:1]
        real_reply = steps.reply

        def reply(argv, cwd):
            if argv[:2] == ["train", "--run"]:
                begun = [a for _, a in steps.log if a[:2] == ["train", "--begin"]]
                name = next(n for n in steps.names if n.split("-")[0] == begun[-1][2])
                return {"landed": [name], "ejected": [],
                        "stopped": {"next": "close", "change": name, "reason": "deploy owed"},
                        "deploys": [{"change": name, "state": "owed", "command": "./admin.sh"}]}
            return real_reply(argv, cwd)

        steps.reply = reply
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        assert "deploy" in out["reason"] and "./admin.sh" in out["reason"], out
        runs = [i for i, (_, a) in enumerate(steps.log) if a[:2] == ["train", "--run"]]
        assert len(runs) == 1, steps.log
        after = [a for _, a in steps.log[runs[0] + 1 :]]
        assert not any(a[:2] == ["train", "--begin"] for a in after), after
    EOF
    grep -n "class Steps" -A40 tests/test_autopilot.py | grep -n "names\|self\.\w* =" | head -20
Exit: 0
Output:
    12:841-        self.main, self.drafts, self.wave = main, drafts, wave
    13:842-        self.readings = {k: list(v) for k, v in (readings or {}).items()}
    17:846-        self.items = SEEDS

### Call 58

Command:
    sed -n 830,955p tests/test_autopilot.py
Exit: 0
Output:
    def _plan_reply(brief: str, wave: list[str], leave: dict | None = None) -> str:
        """A planner's plan (231 R8) placing every candidate the brief lists: `wave`'s in WAVE lines,
        in its order, `leave`'s (seed to its LEAVE line's kind and reason) left, the rest waiting."""
        found = BRIEF_SEED_RE.findall(brief.partition("## In flight")[0])
        leave = leave or {}
        lines = ["## Drafts get lost", ""]
        lines += [f"- WAVE: {s} — tier 1 — it shares no file with the rest" for s in wave]
        lines += [
            f"- WAITS: {s} — after the wave before it"
            for s in found
            if s not in wave and s not in leave
        ]
        lines += [f"- LEAVE: {s} — {why}" for s, why in leave.items()]
        return "\n".join(lines) + "\n"


    def _begin(root: Path, capsys, usd: float = 50.0, **kw) -> dict:
        code, out = _run(
            capsys,
            ap.cmd_autopilot,

### Call 59

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "deploy" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
                "close, the run ending at the first owed or failed"
    E       AssertionError: Run autopilot toward theme:drafts "the drafts theme" (register) until $20.0 or 6.0 hours are spent, review debt reaches 12 or change risk 30, or you turn it off: it plans seeds from the register toward that goal with
    E       assert ", each landed change's deploy (make deploy {id}) run from the main checkout after its close, the run ending at the first owed or failed" in 'Run autopilot toward theme:drafts "the drafts theme" (register) until $20.0 or 6.0
            """448 R14: a train stopped on a landed change's owed or failed deploy is a `deploy_stop`
    E       KeyError: 'deploy_stop'
    E       AssertionError: {'state': 'ended', 'reason': 'no candidate is left within the bounds', 'summary': '.sdlc/reports/autopilot/20261218T114920Z/summary.md', 'id': '20261218T114920Z', ...}
    E       assert ('deploy' in 'no candidate is left within the bounds')
    3 failed, 122 deselected in 0.95s

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''    return {"held": held, "landed": landed, "results": results, "kinds": kinds,
                "stacked": len(batch) > 1,
                "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip''', '''    got = {"held": held, "landed": landed, "results": results, "kinds": kinds,
               "stacked": len(batch) > 1,
               "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip
        # A landed change's deploy owed or failed (448 R14) ends the run: `sdlc.py close` refuses
        # every later close until the person says `deployed`, so no train after it could land.
        if stopped and (why := deploy_stop(run_out.get("deploys") or [], landed)):
            got["deploy_stop"] = why
        return got


    def deploy_stop(deploys: list[dict], landed: list[str]) -> str | None:
        """The first landed change's deploy that is owed or failed, as the run's end names it: the
        change and the command the person types, or the failure's line; None when there is none."""
        for d in deploys:
            if d.get("change") not in landed or d.get("state") not in ("owed", "failed"):
                continue
            if d["state"] == "owed":
                return f"{d['change']}'s deploy is owed: {d.get('command')}"
            return f"{d['change']}'s deploy failed: {d.get('line')}"
        return None''')
    sub('''    if got.get("cancelled"):
            state["cancel"] = True
    ''', '''    if got.get("cancelled"):
            state["cancel"] = True
        if got.get("deploy_stop") and not state.get("deploy_stop"):
            state["deploy_stop"] = got["deploy_stop"]
    ''')
    sub('''            if (cancelled(main) or state.get("code_changed")) and not state["cancel"]:''',
        '''            ends = cancelled(main) or state.get("code_changed") or state.get("deploy_stop")
                if ends and not state["cancel"]:''')
    sub('''    if state.get("cancel"):
            return "cancelled by autopilot --cancel"''', '''    if why := state.get("deploy_stop"):
            return f"{DEPLOY_STOPPED}: {why}"
        if state.get("cancel"):
            return "cancelled by autopilot --cancel"''')
    sub('''def preview_question(goal: dict, bounds: dict, cfg: dict) -> str:
        """The WAIT's question, naming the goal its yes approves with the caps (231 R5). The skill
        quotes it with its values as `<…>` marks (`test_the_skill_quotes_the_preview_question`)."""
        return (''', '''# The run's end when a landing's deploy is owed or failed (448 R14).
    DEPLOY_STOPPED = "a landing's deploy stopped the run"


    def preview_question(goal: dict, bounds: dict, cfg: dict, deploy: str | None = None) -> str:
        """The WAIT's question, naming the goal its yes approves with the caps (231 R5), and with
        `deploy` (the base branch's `land_deploy`, 448 R14) the deploy each landing runs. The skill
        quotes it with its values as `<…>` marks (`test_the_skill_quotes_the_preview_question`)."""
        deploying = (
            f", each landed change's deploy ({deploy}) run from the main checkout after its close, "
            "the run ending at the first owed or failed"
            if deploy
            else ""
        )
        return (''')
    sub('''        "contract, and lands the rest in batches as by=autopilot, pushed as git.push says? "
            "(yes / no)"''', '''        f"contract, and lands the rest in batches as by=autopilot{deploying}, pushed as git.push "
            "says? (yes / no)"''')
    sub('''    question = None if goal is None else preview_question(goal, bounds, cfg)''',
        '''    deploy = factory.landing.base_deploy(main)
        question = None if goal is None else preview_question(goal, bounds, cfg, deploy)''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/autopilot.py; uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "deploy or preview_question" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    1 file left unchanged
    4 passed, 121 deselected in 0.64s

### Call 61

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing/plugins/factory/scripts && grep -n "^PERSON_RE\|^def person_steps\|^def raised_decisions\|^def autopilot_answer\|^AUTOPILOT_UPGRADES\|^AUTOPILOT_AMENDS\|^def _reply_sources\|^RAISED_RE" factory.py
Exit: 0
Output:
    364:PERSON_RE = re.compile(r"^\s*- PERSON:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    446:RAISED_RE = re.compile(r"^\s*- DECISION:\s*\[(blocking|default)(?:\s*:\s*([^\]]*))?\]\s*(.+?)\s*$")
    2890:def person_steps(folder: Path) -> list[str]:
    3325:def raised_decisions(
    3346:def _reply_sources(folder: Path) -> list[tuple[Path, str]]:
    3925:AUTOPILOT_UPGRADES = (
    3933:AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"
    3936:def autopilot_answer(entry: dict) -> tuple[str | None, str | None]:

### Call 62

Command:
    sed -n 2890,2925p factory.py; sed -n 3325,3380p factory.py; sed -n 3920,3960p factory.py
Exit: 0
Output:
        if entry["kind"] == "default":
            return KEPT_ANSWER, None
        if entry["kind"] == "look":
            return LOOK_SEEN, None
        if entry["kind"] == "finding":
            return None, AUTOPILOT_FINDINGS
        if not entry["options"]:
            return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
        answer = entry["options"][0]["option"]
        if UPGRADE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_UPGRADES
        if MOVE_ANSWER_RE.match(answer):
            return None, AUTOPILOT_MOVES
        return answer, None


    @memo_call
    def cmd_answer(root: Path, ident: str, decision: str, by: str) -> int:
        """Answer open ledger line `decision` as autopilot (216 R5, R17): ticked, with
        `DECIDED_AUTOPILOT` and `autopilot_answer()`'s answer, never `DECIDED`, the person's word.

### Call 63

Command:
    grep -n "^def sub_lines\|^def sub_text" -A25 factory.py | head -60; grep -n "^def cmd_decisions" factory.py
Exit: 0
Output:
    3299-    """The lines a raised decision's question `line` continues in, from `lines`, the reply's
    3300-    lines after it: each line indented deeper than `line`, blank lines between them included,
    3301-    stripped and a leading `- ` or `* ` dropped, up to the `- OPTION:`/`- WHY:` run or the first
    3302-    line that isn't deeper; and how many of `lines` they take, blank lines before that run
    3303-    included, so the run reads from there."""
    3304-    indent = len(line) - len(line.lstrip())
    3305-    found, taken = [], 0
    3306-    for i, text in enumerate(lines):
    3307-        if not text.strip():
    3308-            continue
    3309-        if OPTION_RE.match(text) or WHY_RE.match(text):
    3310-            return found, i
    3311-        if len(text) - len(text.lstrip()) <= indent:
    3312-            break
    3313-        found.append(re.sub(r"^[-*]\s+", "", text.strip()))
    3314-        taken = i + 1
    3315-    return found, taken
    3316-
    3317-
    3589:def cmd_decisions(root: Path, ident: str) -> int:

### Call 64

Command:
    grep -n "reraised" factory.py run_state.py autopilot.py | head -20; grep -n "^def reraise_of" -A25 factory.py | head -35
Exit: 0
Output:
    3573-    line, or, with two options or more, its options and why. The raise that filed the line, its
    3574-    own source and text, is never one."""
    3575-    alts = tuple((o["option"], o["notes"]) for o in options)
    3576-    for d in ledger:
    3577-        if not d["decided"] or d["kind"] != kind or raiser(d["source"]) != raiser(source):
    3578-            continue
    3579-        worded = d["text"] in (text, first)
    3580-        if worded and d["source"] == source:
    3581-            continue
    3582-        same = len(options) >= 2 and alts == tuple((o["option"], o["notes"]) for o in d["options"])
    3583-        if worded or (same and why == d["why"]):
    3584-            return d
    3585-    return None
    3586-
    3587-
    3588-@memo_call
    3589-def cmd_decisions(root: Path, ident: str) -> int:
    3590-    """Bring every decision the agents raised into `decisions.md`, once each, with a stable id,
    3591-    and say which blocking ones are still waiting for the person. The ledger is the one place a
    3592-    person answers: ticking a line with ` → decided: <answer>` is the answer. A default raised as

### Call 65

Command:
    grep -n "def answer_calls" -A30 autopilot.py | head -45; grep -n "decided_by\|\"answer\":" factory.py | sed -n 1,12p
Exit: 0
Output:
    814-    return {"results": results, "calls": calls}
    815-
    816-
    817-def finish(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
    818-    """A change whose decision is in: held for any cause `hold_causes()` finds, and handed back at
    819-    `stage: test` for the person's landing as the supervisor's own step 3 does (265), whatever
    820-    its decision; else its open defaults and looks answered as autopilot, and set at `stage:
    821-    test`, ready to land."""
    822-    folder = tree / factory.work_rel(tree) / name
    3005:        if d["kind"] == "blocking" and d["decided_by"] == by
    3019:        if d["kind"] == "blocking" and d["decided_by"] == by and m:
    3137:        "round": n, "decision": entry["id"], "question": entry["text"], "answer": entry["answer"],
    3263:                    "answer": answer.strip() or None,
    3266:                    "decided_by": (
    3654:            | {"decided": False, "open": True, "answer": None, "superseded_by": None}
    3682:            | {"decided": False, "open": True, "answer": None, "current": True}
    3722:            | {"decided": False, "open": True, "answer": None, "current": True}
    3883:        {"id": d["id"], "kind": d["kind"], "question": d["text"], "answer": d["answer"]}
    3884:        for d in ledger if d["decided_by"] == "autopilot"
    3995:                 "answer": answer, "by": "autopilot"})  # fmt: skip

### Call 66

Command:
    cd <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing && sed -n 1955,2035p tests/test_factory_loop.py; sed -n 100,170p tests/factory_helpers.py; sed -n 225,245p tests/factory_helpers.py; sed -n 1,40p tests/test_factory_loop.py | grep -n "import\|from"
Exit: 0
Output:
    # ---------------------------------------------------------------- the stop record (085)


    def _record(root, capsys, head: str) -> tuple[int, dict]:
        return _run(capsys, factory.cmd_verdicts, root, "008", head, True)


    def _head(root: Path) -> str:
        return _git(root, "rev-parse", "--short", "HEAD")

    8:from __future__ import annotations
    10:import copy
    11:import inspect
    12:import re
    13:import tomllib
    14:from pathlib import Path
    16:import pytest
    17:from factory_helpers import (

### Call 67

Command:
    sed -n 17,45p tests/test_factory_loop.py; grep -n "def _round\b\|def _round(" -A12 tests/factory_helpers.py | head -16
Exit: 0
Output:
        _review,
        _round,
        _run,
        _step,
        _tier1_run,
        _touch,
        _upgraded,
    206:def _round(root: Path, n: int, **verdicts: str) -> None:
    207-    """Review round `n`, as the loop makes one: after the builder's report for that round."""
    208-    if not (root / ".sdlc" / "work" / NAME / "build" / f"round-{n}.md").exists():
    209-        _build_report(root, n)
    210-    for role in FULL:
    211-        verdict = verdicts.get(role, "PASS")
    212-        changes = (f"{role} fix {n}",) if verdict == "CHANGES" else ()
    213-        _review(root, n, role, f"VERDICT: {verdict}", *changes)
    214-
    215-
    216-# ---------------------------------------------------------------- start
    217-
    218-

### Call 68

Command:
    cat >> tests/test_factory_loop.py <<'EOF'


    # ---------------------------------------------------------------- a step before the slow gate (448)


    @pytest.mark.parametrize(
        ("line", "step", "before"),
        [
            ("- PERSON: [before build] run the admin deploy, the maintainer",
             "run the admin deploy, the maintainer", True),
            ("- PERSON: [Before Build] R4: create the tables, the admin",
             "R4: create the tables, the admin", True),
            ("- PERSON: [ before   build ] make the tables, the admin",
             "make the tables, the admin", True),
            ("- PERSON: `[before build]` R4: make the tables, the admin",
             "R4: make the tables, the admin", True),
            ("- PERSON: [BEFORE BUILD]  upload the key, the person", "upload the key, the person", True),
            ("- PERSON: R4: make the tables [before build], the admin",
             "R4: make the tables [before build], the admin", False),
            ("- PERSON: R4: upload the logo, the person", "R4: upload the logo, the person", False),
        ],
    )  # fmt: skip
    def test_the_before_build_marker_is_read_right_after_person(line, step, before) -> None:
        """448 R15: `[before build]` right after `- PERSON:`, any case, any run of spaces inside, with
        or without one pair of backticks, marks the step; anywhere else it is the step's own text."""
        assert factory.person_step(line) == (step, before)


    def test_person_steps_list_a_marked_step_without_its_marker(tmp_path) -> None:
        """448 R15: `person_steps()` keeps listing a before-build step, its marker dropped."""
        root = _change(tmp_path)
        _build_report(
            root, 1, "- PERSON: [before build] R4: create the tables, the admin\n",
            "- PERSON: upload the logo, the person\n",
        )  # fmt: skip
        folder = root / ".sdlc" / "work" / NAME
        assert factory.person_steps(folder) == [
            "R4: create the tables, the admin", "upload the logo, the person",
        ]  # fmt: skip


    def test_a_before_build_step_is_filed_once_as_a_blocking_line(tmp_path, capsys) -> None:
        """448 R16: `decisions` files each before-build step once as an open blocking line, its text
        `Before the slow gate: <step>`, from the builder's round, its options `done` then `not
        needed`; `verdicts` then names `decide`, and a rerun, or a later round repeating it, adds
        nothing."""
        root = _change(tmp_path)
        _build_report(
            root, 1, "- PERSON: [before build] R4: create the tables, the admin\n",
            "- PERSON: [before build] load the seed rows, the admin\n",
            "- PERSON: upload the logo, the person\n",
        )  # fmt: skip
        _round(root, 1)
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["added"] == ["D1", "D2"], out
        folder = root / ".sdlc" / "work" / NAME
        ledger = factory.read_ledger(folder)
        assert [d["text"] for d in ledger] == [
            "Before the slow gate: R4: create the tables, the admin",
            "Before the slow gate: load the seed rows, the admin",
        ]
        for d in ledger:
            assert (d["kind"], d["source"], d["open"]) == ("blocking", "builder round 1", True)
            assert [o["option"] for o in d["options"]] == ["done", "not needed"]
        out = _verdicts(root, capsys)
        assert (out["next"], out["pending"]) == ("decide", ["D1", "D2"]), out
        before = (folder / "decisions.md").read_text(encoding="utf-8")
        _run(capsys, factory.cmd_decisions, root, "008")
        assert (folder / "decisions.md").read_text(encoding="utf-8") == before
        _build_report(root, 2, "- PERSON: [before build] R4: create the tables, the admin\n")
        _run(capsys, factory.cmd_decisions, root, "008")
        assert (folder / "decisions.md").read_text(encoding="utf-8") == before


    @pytest.mark.parametrize(
        ("answer", "listed"),
        [("done", False), ("not needed: the gate reads none", False), ("later", True), (None, True)],
    )
    def test_a_decided_before_build_step_leaves_the_persons_steps(tmp_path, capsys, answer, listed):
        """448 R18: a before-build step the person decided `done` or `not needed` leaves
        `person_steps()`, so the landing never names it again; open, or answered otherwise, it
        stays."""
        root = _change(tmp_path)
        _build_report(root, 1, "- PERSON: [before build] R4: create the tables, the admin\n")
        _run(capsys, factory.cmd_decisions, root, "008")
        folder = root / ".sdlc" / "work" / NAME
        path = folder / "decisions.md"
        if answer is not None:
            text = path.read_text(encoding="utf-8")
            line = "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, the admin"
            assert line in text, text
            ticked = line.replace("- [ ]", "- [x]") + f"{factory.DECIDED}{answer}"
            path.write_text(text.replace(line, ticked), encoding="utf-8")
        want = ["R4: create the tables, the admin"] if listed else []
        assert factory.person_steps(folder) == want
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "before_build or marked_step" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AttributeError: module 'factory_under_test' has no attribute 'person_step'
    E       AssertionError: assert ['[before bui..., the person'] == ['R4: create ..., the person']
    E
    E         At index 0 diff: '[before build] R4: create the tables, the admin' != 'R4: create the tables, the admin'
    E         Use -v to get more diff
    E       AssertionError: {'change': '008-reopen-drafts', 'decisions': [], 'added': [], 'pending': [], ...}

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''PERSON_RE = re.compile(r"^\\s*- PERSON:\\s*(?!\\s*(?i:none|n/?a)\\.?\\s*$)(.+?)\\s*$")
    ''', '''PERSON_RE = re.compile(r"^\\s*- PERSON:\\s*(?!\\s*(?i:none|n/?a)\\.?\\s*$)(.+?)\\s*$")
    # A person's step the slow gate needs done first (448 R15): `[before build]` right after
    # `- PERSON:`, any case, any run of spaces inside, in one pair of backticks or none. Filed as a
    # blocking ledger line, `BEFORE_BUILD_TEXT` and the step, that autopilot never answers (R16, R17).
    BEFORE_BUILD_RE = re.compile(r"^`?\\[\\s*before\\s+build\\s*\\]`?\\s*", re.I)
    BEFORE_BUILD_TEXT = "Before the slow gate: "
    # The person's answers that take a before-build step off the landing's list (R18).
    BEFORE_BUILD_SETTLED_RE = re.compile(r"^\\s*(done|not needed)\\b", re.I)
    ''')
    sub('''def person_steps(folder: Path) -> list[str]:
        """The person's steps the current run's builder reports name (`PERSON_RE`), each once by its
        whitespace collapsed, in round then line order: from `build/round-<N>.md` alone, N from the
        run's first round (the newer of the newest restart's and the upgrade's, as
        `_rounds_at_depth()` reads them) to the newest; an earlier run's were sent back with its code,
        and a gate's or a landing's record is no builder report (250 R2)."""
        restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]
        first = max([1] + [r["round"] for r in restarts[-1:]] + ([upgrade["round"]] if upgrade else []))
        steps: list[str] = []
        for n in range(first, build_round(folder) + 1):
            path = folder / "build" / f"round-{n}.md"
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            for m in filter(None, map(PERSON_RE.match, lines)):
                step = " ".join(m.group(1).split())
                if step not in steps:
                    steps.append(step)
        return steps
    ''', '''def person_step(line: str) -> tuple[str, bool] | None:
        """A `- PERSON:` line's step, its whitespace collapsed and its `[before build]` marker
        (`BEFORE_BUILD_RE`) dropped, and whether it had one (448 R15); None for no step."""
        m = PERSON_RE.match(line)
        if not m:
            return None
        text = m.group(1)
        marked = BEFORE_BUILD_RE.match(text)
        step = " ".join(text[marked.end() :].split()) if marked else " ".join(text.split())
        return (step, bool(marked)) if step else None


    def person_lines(folder: Path) -> list[tuple[int, str, bool]]:
        """Each person's step the current run's builder reports name, once, as (the round that first
        names it, its step, whether it is marked before build), in round then line order: from
        `build/round-<N>.md` alone, N from the run's first round (the newer of the newest restart's
        and the upgrade's, as `_rounds_at_depth()` reads them) to the newest; an earlier run's were
        sent back with its code, and a gate's or a landing's record is no builder report (250 R2)."""
        restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]
        first = max([1] + [r["round"] for r in restarts[-1:]] + ([upgrade["round"]] if upgrade else []))
        found: list[tuple[int, str, bool]] = []
        for n in range(first, build_round(folder) + 1):
            path = folder / "build" / f"round-{n}.md"
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            for step, before in filter(None, map(person_step, lines)):
                if all(step != s for _, s, _ in found):
                    found.append((n, step, before))
        return found


    def person_steps(folder: Path) -> list[str]:
        """The person's steps the current run's builder reports name (`person_lines()`), each once,
        a before-build step's marker dropped (448 R15), leaving out a before-build step whose ledger
        line the person decided `done` or `not needed` (R18): it was done, or needed by nothing, before
        the slow gate, so the landing never names it again."""
        settled = {
            d["text"]
            for d in read_ledger(folder)
            if d["kind"] == "blocking" and d.get("decided_by") == "person"
            and BEFORE_BUILD_SETTLED_RE.match(d.get("answer") or "")
        }  # fmt: skip
        return [s for _, s, before in person_lines(folder)
                if not (before and BEFORE_BUILD_TEXT + s in settled)]  # fmt: skip


    def before_build_raises(
        folder: Path,
    ) -> list[tuple[str, str, str, list[dict], str | None, str, str | None]]:
        """Each before-build step of the current run's builder reports (448 R16) as a raise in
        `raised_decisions()`'s shape: a blocking line, `BEFORE_BUILD_TEXT` and the step, from the
        builder's round that first names it, its options `done` and `not needed`. Its why names the
        step, so no two steps read as one raise (`reraise_of()`, `cmd_decisions()`'s `by_alts`)."""
        options = [
            {"option": "done", "notes": "you did it: the build goes on to its slow gate"},
            {"option": "not needed", "notes": "the slow gate doesn't need it: the build goes on"},
        ]
        found = []
        for n, step, before in person_lines(folder):
            if before:
                text = BEFORE_BUILD_TEXT + step
                why = f"the builder marked `{step}` as needed before the slow gate runs"
                found.append((f"builder round {n}", "blocking", text, options, why, text, None))
        return found
    ''')
    sub('''                found.append((source, m.group(1), text, *sub_lines(rest), m.group(3),
                                  normal_reason(m.group(2))))  # fmt: skip
        return found
    ''', '''                found.append((source, m.group(1), text, *sub_lines(rest), m.group(3),
                                  normal_reason(m.group(2))))  # fmt: skip
        return found + before_build_raises(folder)
    ''')
    sub('''AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"
    ''', '''AUTOPILOT_AMENDS = "adding a requirement to the spec is the person's"

    AUTOPILOT_PERSON = "a step before the slow gate is the person's to do: autopilot never answers one"
    ''')
    sub('''    if not entry["options"]:
            return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
        answer = entry["options"][0]["option"]''', '''    if entry["text"].startswith(BEFORE_BUILD_TEXT):
            # Ticking `done` would say a step nobody ran was run (448 R17).
            return None, AUTOPILOT_PERSON
        if not entry["options"]:
            return None, f"{entry['id']} is blocking with no option recommended: it is the person's"
        answer = entry["options"][0]["option"]''')
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_loop.py; uv run --group dev pytest -q -p no:randomly tests/test_factory_loop.py -k "before_build or marked_step or person" 2>&1 | grep -E "^E |passed|failed" | head -12
Exit: 0
Output:
    2 files left unchanged
    37 passed, 143 deselected in 3.04s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 70

Command:
    grep -n "person_steps\|\"person\"\]\|\[\"person\"\]\|get(\"person\")" plugins/factory/scripts/*.py scripts/factory_records.py | head -20
Exit: 0
Output:
    plugins/factory/scripts/factory.py:362:# run nowhere, and the landing shows it for the person to run or confirm (`person_steps()`). An
    plugins/factory/scripts/factory.py:2927:def person_steps(folder: Path) -> list[str]:
    plugins/factory/scripts/factory.py:4402:      its builder report says no test can show. A person's step (`person`, `person_steps()`)
    plugins/factory/scripts/factory.py:9706:        if person := state.get("person") or []:
    plugins/factory/scripts/landing.py:604:    (`factory.person_steps()`, never a check), its skills' cases with the cap, its undone notes,
    plugins/factory/scripts/landing.py:666:        "person": factory.person_steps(folder),
    plugins/factory/scripts/landing.py:781:        lines += listed("Person's steps", c.get("person") or [])
    plugins/factory/scripts/landing.py:1229:    if n := len(parts["person"]):
    plugins/factory/scripts/landing.py:1326:    if any(c.get("person") for c in batch):
    plugins/factory/scripts/run_state.py:206:    out["person"] = factory.person_steps(folder)

### Call 71

Command:
    grep -rn "PERSON_RE\|- PERSON:" scripts/*.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 72

Command:
    sed -n 66,82p tests/test_autopilot.py; grep -n "def test_autopilot_decision_is_ticked_but_never_the_persons" -A40 tests/test_autopilot.py | grep -n "upgrade\|D4\|_ledger\|autopilot_running" ; grep -n "def test_autopilot_never_upgrades" -A22 tests/test_autopilot.py
Exit: 0
Output:
    1531-    upgrade = (
    1532-        "- [ ] D1 (builder round 1, blocking): Upgrade to Tier 2?\n"
    1533-        "  - OPTION: upgrade to Tier 2 — needs a spec\n  - OPTION: stay Tier 1 — narrow\n"
    1534-    )
    1535-    root, steps = _one_change(
    1536-        tmp_path, capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
    1537-    )
    1538-    steps.hooks["decisions"] = _writes_ledger(upgrade)
    1539-    _loop(root, capsys)
    1540-    _, mine, folder = _only(root)
    1541-    assert mine["place"] == "held" and "never upgrades" in mine["why"], mine
    1542-    assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")
    1543-    assert not steps.ran("upgrade") and not [a for _, a in steps.log if "upgrade" in a]
    1544-    root2, steps2 = _one_change(tmp_path / "two", capsys, monkeypatch, ["build", "upgrade"])
    1545-    _loop(root2, capsys)
    1546-    assert _only(root2)[1]["place"] == "held" and not steps2.ran("upgrade")
    1547-
    1548-
    1549-def test_autopilot_never_moves_a_requirement(tmp_path, capsys, monkeypatch) -> None:
    1550-    """241 R15: a blocking decision recommending `move R<n> to Verification` is held, never

### Call 73

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    def test_autopilot_never_answers_a_before_build_step(tmp_path, capsys, monkeypatch) -> None:
        """448 R17: a blocking line filed for a before-build step is the person's: `autopilot_answer()`
        gives `AUTOPILOT_PERSON`, `answer --by autopilot` refuses it and writes nothing, and the loop
        holds the change."""
        line = (
            "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, the "
            "admin\n  - OPTION: done — you did it\n  - OPTION: not needed — nothing needs it\n"
        )
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        path = folder / "decisions.md"
        path.write_text("# Decisions\n\n" + line, encoding="utf-8")
        [entry] = factory.read_ledger(folder)
        assert factory.autopilot_answer(entry) == (None, factory.AUTOPILOT_PERSON)
        before = path.read_bytes()
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        code, out = _run(capsys, factory.cmd_answer, root, "008", "D1", "autopilot")
        assert code == 1 and out["refusals"] == [factory.AUTOPILOT_PERSON], out
        assert path.read_bytes() == before
        root, steps = _one_change(
            tmp_path / "loop", capsys, monkeypatch, ["build", {"next": "decide", "pending": ["D1"]}]
        )
        steps.hooks["decisions"] = _writes_ledger(line)
        _loop(root, capsys)
        _, mine, folder = _only(root)
        assert mine["place"] == "held" and factory.AUTOPILOT_PERSON in mine["why"], mine
        assert "- [ ] D1" in (folder / "decisions.md").read_text(encoding="utf-8")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "before_build" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    1 passed, 125 deselected in 0.67s

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "before_build" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ('done', None) == (None, 'a ste... answers one')
    E
    E         At index 0 diff: 'done' != None
    E         Use -v to get more diff

### Call 75

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "before_build" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 125 deselected in 0.69s

### Call 76

Command:
    uv run --group dev pytest -q -p no:randomly -n 1 tests/test_autopilot.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_modules.py tests/test_status.py tests/test_deploy.py tests/test_cleanup.py 2>&1 | tail -8
Exit: 0
Output:
    E         Extra items in the right set:
    E         'deploy'
    E         Use -v to get more diff

    tests/test_autopilot.py:309: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AssertionError...
    1 failed, 666 passed in 169.74s (0:02:49)

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.42s

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    ''', '''close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    land_deploy = "make deploy {id}"            # unset by default: close runs it from the main checkout after a change lands
    ''')
    sub('''`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, each acceptance check, and''',
        '''`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    each acceptance check, and''')
    sub('''the human; the close has landed all the same, and won't run it again.
    ''', '''the human; the close has landed all the same, and won't run it again.

    `commands.land_deploy` names a landed change's deploy, `{id}` its number. Unset by default, and
    then close does nothing new. When the base branch's config from before the merge names it (so a
    change that adds or edits it takes effect from the next close, as the cleanup's keys do), `sdlc.py
    close` runs it once for a shipped change, from the main checkout, after the push (or the nudge)
    and before the cleanup, with thirty minutes to finish, and `/sdlc:close`'s question names it. A
    dropped change lands nothing, so it deploys nothing. The deploy's own output says what it means:

    - exit 0 is `done`, and close reports `deploy: {state: done}`;
    - a last non-empty stdout line `SDLC-OWED: <command>`, whatever the exit, is `owed`: a step only a
      person can take, such as an admin-only migration. Close reports the command for the person to
      run, and never runs it itself;
    - any other exit, a timeout or a command that can't start is `failed`, with its exit and its last
      line.

    Either way the change has landed and close exits 0. Close never retries a deploy, a rerun of close
    included: a deploy has effects outside the repo. A refused push never runs the deploy: it is
    `owed`, its command the deploy itself, and `why` says the push was refused.

    Close keeps each deploy that isn't done in `sdlc-deploy.json` in the git common dir, state like the
    caches, in no checkout. It writes `pending` with the `Close` commit, under the same lock, so a close
    that stops before its deploy still leaves it seen, and runs the deploy only while that entry is
    `pending`. A `done` deploy leaves no entry; an `owed` or `failed` one keeps its command or line.
    While any entry is there for another change, in any state, close refuses the next change (and
    `--check` says so), naming what to run, then `sdlc.py deployed <NNN>`: the person's word that the
    deploy is done, which removes the entry and runs nothing. `status` and the board show each entry
    under Needs you until then. The factory's landing train stops after a close whose deploy is owed
    or failed, with that change landed (*The factory*, `plugins/factory/README.md`).
    ''')
    p.write_text(t)
    EOF
    grep -n "SDLC-OWED" docs/REFERENCE.md | head -3
Exit: 0
Output:
    155:- a last non-empty stdout line `SDLC-OWED: <command>`, whatever the exit, is `owed`: a step only a

### Call 79

Command:
    grep -n "so a change can't turn on its own, and it is the one thing close deletes" -A4 AGENTS.md; grep -n "through \`sdlc\`'s own \`ship\` and \`close\` of its own version" -A2 AGENTS.md
Exit: 0
Output:
    150:so a change can't turn on its own, and it is the one thing close deletes beyond the change's own
    151-folder, worktree and branch, only behind the question's yes. In this repo, close hands itself to
    152-`main`'s script and then to the merged one (`_handoff()`), and the commands ship runs from a
    153-change's worktree to the change's own script (`_own_script()`): CONTRIBUTING.md, *When a change
    154-lands*.
    388:through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
    389-(`cmd_train()`, its state `TRAIN_STATE` in the git common dir, never in a tree), each change
    390-committed by `land` (which no longer runs `base`), stacked on the one before it by the factory's own

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("AGENTS.md")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''folder, worktree and branch, only behind the question's yes. In this repo, close hands itself to
    ''', '''folder, worktree and branch, only behind the question's yes. The host's `land_deploy`, read the
    same way, is the one host command close runs for a landed change (`_step_deploy()`), once, after
    the push and before the cleanup, never retried: owed (`SDLC-OWED:`) or failed is a report key,
    never a failed close. Its record, `DEPLOY_RECORD` in the git common dir, holds it `pending` from
    the `Close` commit, under the same lock, until it is done or the person's `deployed`, and close
    refuses another change while it holds one (`_open_deploys()`). In this repo, close hands itself to
    ''')
    sub('''through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`): a batch lands as a train
    ''', '''through `sdlc`'s own `ship` and `close` of its own version (`sdlc_path()`), so `land --close` runs
    the host's deploy through `sdlc`'s close, never a deploy of its own, and the loop stops after a
    close whose deploy is owed or failed (`_deploy_stop()`): a batch lands as a train
    ''')
    p.write_text(t)
    lines = t.splitlines()
    print([n for n, l in enumerate(lines, 1) if len(l) > 100])
    EOF
Exit: 0
Output:
    []

### Call 81

Command:
    grep -n "PERSON:\|push was refused\|push_failed\|refused push" plugins/factory/README.md plugins/factory/agents/builder.md plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/*.md plugins/factory/skills/autopilot/SKILL.md | head -20
Exit: 0
Output:
    plugins/factory/README.md:191:  both cleared, a refused push, a command or agent that fails), naming why and the way on. A
    plugins/factory/README.md:580:  approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
    plugins/factory/agents/builder.md:257:`- PERSON: <what, who runs it>` (`- PERSON: R4: run the paid eval suite and check it passes, the
    plugins/factory/agents/builder.md:260:their yes. Write `- PERSON:` when a person can do or confirm it at the landing, and
    plugins/factory/skills/build/SKILL.md:866:     call. When `verdicts` lists `person`, the person's steps the builder named (`- PERSON:`),
    plugins/factory/skills/land/SKILL.md:78:name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),
    plugins/factory/skills/land/SKILL.md:344:`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a

### Call 82

Command:
    sed -n 186,196p plugins/factory/README.md; sed -n 576,586p plugins/factory/README.md; sed -n 252,268p plugins/factory/agents/builder.md; sed -n 862,872p plugins/factory/skills/build/SKILL.md; sed -n 338,352p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
         nothing, and the landing shows them to the person.

         ```bash
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py carry <NNN> && \
         uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task approve
    **It stops at the first of these**, exits, and changes nothing more: an ejection with any other
    `cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    mend, acceptance checks failing as stacked; `refusal`: a landing command's own), a train `stop`
    (the base branch moved past `land.moves`, the first change at fault twice in a row, a worktree
    gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    the yes, and the read-only list or the approver didn't clear it: the reason says which), a
    `commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    command that refuses or an agent session that fails, a cancel, or the same step named twice with
    nothing changed.

    **When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,
    `gates`, `ungated` (why no gate ran, when the base branch names no `[commands] check`; null
    otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
    whose record couldn't be written with its `problems`: say each), and either
    `done: true` (go to Step 4) or `stopped`, with its `next`, `change`, `cause`, `reason` and

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("plugins/factory/README.md", '''  both cleared, a refused push, a command or agent that fails), naming why and the way on. A
    ''', '''  both cleared, a refused push, a deploy owed or failed, a command or agent that fails), naming
      why and the way on. When the base branch names `[commands] land_deploy`, each change's
      `sdlc.py close` runs its deploy after its close (the factory runs none of its own), every
      change carries a `deploy` signal so the batch never passes itself, and the question names the
      command. A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stops the train
      with that change landed, never an ejection or an undo: run what the stop says, then `sdlc.py
      deployed <NNN>`, then `/sdlc-factory:land` again. Autopilot ends its run there. A
    ''')
    edit("plugins/factory/README.md", '''  `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. It stops nothing: a round with kept
    ''', '''  `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. One the slow gate (`[commands]
      build`) needs done before it runs, such as an admin-only deploy that makes the tables it reads,
      is marked `- PERSON: [before build] <step>`: `decisions` files it as a blocking line,
      `Before the slow gate: <step>`, its options `done` and `not needed`, so the build stops at
      `decide` and asks you then, not the train at its tip; autopilot never answers it, and a step you
      answer `done` or `not needed` leaves the landing's list. Any other step stops nothing: a round with kept
    ''')
    edit("plugins/factory/agents/builder.md", '''numbered requirement no test can show still asks `move`/`keep` first (below). A person's step
    never stands in for a test the repo could run, and never goes in `checks.md`.
    ''', '''numbered requirement no test can show still asks `move`/`keep` first (below). A person's step
    never stands in for a test the repo could run, and never goes in `checks.md`.

    **A step the slow gate needs first.** When a person's step must happen before the host's slow
    gate (`[commands] build`) can pass, such as an admin-only deploy that creates the tables it reads,
    mark it right after `- PERSON:`: `- PERSON: [before build] <what, who runs it>`. That one stops
    the build where the person can do it: it is filed as a blocking line, `Before the slow gate:
    <step>`, and the person answers `done` or `not needed`. Write the marker only for a step the slow
    gate really needs first; a step the landing can show is a plain `- PERSON:` line.
    ''')
    edit("plugins/factory/skills/build/SKILL.md", '''     the approver is told of them, to judge the rest as if each is done at the landing; they stop
         nothing, and the landing shows them to the person.
    ''', '''     the approver is told of them, to judge the rest as if each is done at the landing; they stop
         nothing, and the landing shows them to the person. A step the builder marked `- PERSON:
         [before build]`, one the slow gate needs done first, is the exception: `decisions` files it
         as a blocking line, `Before the slow gate: <step>`, with the options `done` and `not
         needed`, so `verdicts` names `decide` and the person answers it now, as any blocking line;
         one they answer `done` or `not needed` leaves `person`.
    ''')
    edit("plugins/factory/skills/land/SKILL.md", '''`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    ''', '''`commit` whose `before` names what hasn't run, a refused push (the change has landed; `/sdlc:publish` pushes it), a
    deploy owed or failed (the change has landed, and `sdlc.py close` ran its deploy once and never
    runs it again: report the stop's `reason` and `way_on` as they are, the command to run or the
    failure's line, then `sdlc.py deployed <NNN>` for the person to run, then `/sdlc-factory:land`
    again; the JSON's `deploys` lists each close's deploy state), a
    ''')
    EOF
    grep -n "land_deploy\|deploy" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
    345:deploy owed or failed (the change has landed, and `sdlc.py close` ran its deploy once and never
    347:failure's line, then `sdlc.py deployed <NNN>` for the person to run, then `/sdlc-factory:land`
    348:again; the JSON's `deploys` lists each close's deploy state), a

### Call 84

Command:
    grep -n "^> \`Run autopilot" -A6 plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    120:> `Run autopilot toward <goal.arg> "<goal.title>" (<goal.source>) until $<usd> or <hours> hours are spent, review debt reaches <debt> or change risk <risk>, or you turn it off: it plans seeds from the register toward that goal within th
    121-
    122-Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    123-an option in that order, labelled as written, `header` the skill's name, and `autopilot --preview`'s
    124-`shown`, exactly as printed, as the `preview` of each yes option. A preview past 40 lines keeps its
    125-approving part and ends "… <k> more lines in <path>", or "… <k> more lines, shown above" when no
    126-file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves;

### Call 85

Command:
    grep -n "^- \*\*\`/sdlc:close\`\|^- \*\*\`/sdlc-factory:land\`\|^- \*\*\`Needs you\`\|^- \*\*\`instruct\`" docs/FEATURES.md; sed -n 52,60p docs/FEATURES.md
Exit: 0
Output:
    81:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*), kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git
    92:- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `command:steward` (uneva
    113:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `plugins/factory/ski
    170:- **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.
    ## Vocabulary

    - **`change`**: one piece of work with a number and a slug (`NNN-slug`), its folder under `.sdlc/work/`, its branch and its worktree, from `/sdlc:intent` until close or drop. Specified: `guide/process.md`. Depends on: `intent.md`.
    - **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
    - **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` and the factory's `ga
    - **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's tip. Specified: `gui
    - **`WAIT`**: the one step in a writing skill where it stops and asks the person a literal question in a dialog; only a chosen yes lets it write. Specified: `guide/process.md`. Depends on: nothing.
    - **`approval`**: a person's yes at a WAIT, the only thing that lets a writing skill write; never a gate, which runs a command. A factory landing's WAIT approves itself only on a batch with no risk signal. Specified: `guide/process.md`. Dep
    - **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a person's

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    t = p.read_text()
    lines = t.split("\n")
    [i] = [n for n, l in enumerate(lines) if l.startswith("- **`land deploy`**")]
    entry = lines.pop(i)
    [j] = [n for n, l in enumerate(lines) if l.startswith("- **`slow gate`**")]
    lines.insert(j + 1, entry)
    p.write_text("\n".join(lines))
    EOF
    grep -n "land deploy" docs/FEATURES.md | cut -c1-60
Exit: 0
Output:
    58:- **`land deploy`**: a host's deploy of a landed change,

### Call 87

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 88

Command:
    uv run --quiet --script scripts/sdlc.py accept 448
Exit: 1
Output:
          "command": "sed -n '1,/^\"\"\"$/p' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -qF \"The host's deploy, the base branch's \\`[commands] land_deploy\\`, is never one of the factory's\" && sed -n '1,/^\"\"\"$/p' pl
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The feature map has the deploy, and deployed is a command",
          "command": "grep -qF '- **`land deploy`**: ' docs/FEATURES.md && grep -F '- **`land deploy`**: ' docs/FEATURES.md | grep -qF 'Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:close`, `Needs you`.' && grep -qF '    \"deployed\",' scr
          "exit": 2,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": "grep: invalid option --  \nusage: grep [-abcdDEFGHhIiJLlMmnOopqRSsUVvwXxZz] [-A num] [-B num] [-C[num]]\n\t[-e pattern] [-f file] [--binary-files=value] [--color=when]\n\t[--context[=num]] [--directories=action] [--label] [
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 89

Command:
    grep -n '"- PERSON:' .sdlc/work/448-run-a-hosts-deploys-after-each-landing/checks.md; grep -n "grep -qF '\`- PERSON" .sdlc/work/448-run-a-hosts-deploys-after-each-landing/checks.md | head -2
Exit: 0
Output:
    39:tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '`- PERSON: [before build] <step>`' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'A deploy that is owed (its last line `SDLC-OWED: <command>`) or failed stop
    47:tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '`- PERSON: [before build] <what, who runs it>`' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'Write the marker only for a step the slow gate

### Call 90

Command:
    uv run --quiet --script scripts/sdlc.py accept 448
Exit: 0
Output:
          "command": "sed -n '1,/^\"\"\"$/p' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -qF \"The host's deploy, the base branch's \\`[commands] land_deploy\\`, is never one of the factory's\" && sed -n '1,/^\"\"\"$/p' pl
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The feature map has the deploy, and deployed is a command",
          "command": "grep -qF -- '- **`land deploy`**: ' docs/FEATURES.md && grep -F -- '- **`land deploy`**: ' docs/FEATURES.md | grep -qF 'Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:close`, `Needs you`.' && grep -qF '    \"deployed\"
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

### Call 91

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
        --> tests/test_land.py:7098:10
         |
    7096 |     change's number; unset, the question and `shown` are as they were."""
    7097 |     root = _repo(tmp_path)
    7098 |     one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
         |          ^^^
    7099 |     _deploy_main(root, None)
    7100 |     _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
         |
    help: Remove assignment to unused variable `two`
         |
    7097 |     root = _repo(tmp_path)
         -     one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
    7098 +     one, _two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
    7099 |     _deploy_main(root, None)
         |
    note: This is an unsafe fix and may change runtime behavior

    Found 6 errors.
    2 unsafe fixes available with `--fix --unsafe-fixes`.

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    edit("plugins/factory/scripts/landing.py", '''    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
        `deploys`, each close's deploy as it reported it (448 R13), and `done` or `stopped`. A stop that names a change is recorded in its''', '''    made, `released`, each hold its closes released (303 R8), as `land --close` gave them,
        `deploys`, each close's deploy as it reported it (448 R13), and `done` or `stopped`. A stop
        that names a change is recorded in its''')
    edit("scripts/sdlc.py", '''        return f"{change}'s deploy failed{code}: {entry.get('line')}; fix it and run it by hand, {done}"''',
    '''        said = entry.get("line")
            return f"{change}'s deploy failed{code}: {said}; fix it and run it by hand, {done}"''')
    edit("tests/test_factory_loop.py", '''        ("- PERSON: [BEFORE BUILD]  upload the key, the person", "upload the key, the person", True),''',
    '''        ("- PERSON: [BEFORE BUILD]  upload the key, the person",
             "upload the key, the person", True),''')
    edit("tests/test_factory_loop.py", '''        line = "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, the admin"''',
    '''        line = (
                "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, "
                "the admin"
            )''')
    edit("tests/test_land.py", '''    one, two = _ready(root, "one", "one's"), _ready(root, "two", "two's")
        _deploy_main(root, None)''', '''    _ready(root, "one", "one's")
        _ready(root, "two", "two's")
        _deploy_main(root, None)''')
    EOF
    uv run --group dev ruff format . && uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    1 file reformatted, 414 files left unchanged
    All checks passed!
    415 files already formatted
    [This command modified 3 files you've previously read: plugins/factory/scripts/landing.py, scripts/sdlc.py, tests/test_autopilot.py. Call Read before editing.]

### Call 93

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 448
Exit: 1
Output:
                    for node in ast.walk(adapter)
                    if isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id.startswith("cmd_")
                    and node.func.id in defined
                }
                if len(called) == 1:
                    (handler,) = called
                    if after.get(handler) != adapter.name:
                        misplaced.append((name, handler, after.get(handler)))
    >       assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
    E       AssertionError: sdlc.py: adapters not beside their handler: [('deployed', 'cmd_deployed', '_vouch')]
    E       assert not [('deployed', 'cmd_deployed', '_vouch')]

    tests/test_registry.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]
    3 failed, 6912 passed, 76 skipped in 470.89s (0:07:50)

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, old, new):
        p = Path(path); t = p.read_text()
        assert t.count(old) == 1, (path, old)
        p.write_text(t.replace(old, new))
    adapter = '''

    @command(
        "deployed",
        "the person's word that a landed change's owed or failed deploy is done: remove its entry "
        "from the deploy record, so the next close goes ahead; runs nothing",
        arg("id", help="the change, e.g. 023"),
    )
    def cli_deployed(root: Path, home: Path, args) -> int:
        return cmd_deployed(root, args.id)
    '''
    edit("scripts/sdlc.py", adapter, "\n")
    edit("scripts/sdlc.py", '''    print(json.dumps({"removed": found[0], "was": entry}, indent=2, ensure_ascii=False))
        return 0
    ''', '''    print(json.dumps({"removed": found[0], "was": entry}, indent=2, ensure_ascii=False))
        return 0
    ''' + adapter)
    edit("tests/test_land.py", '''def test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it(
        tmp_path, capsys, monkeypatch
    ) -> None:''', '''def test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it(tmp_path, capsys) -> None:''')
    EOF
    uv run --group dev ruff format scripts/sdlc.py tests/test_land.py && grep -n "def cmd_deployed\|def cli_deployed\|def cli_close\|def cli_retro\b" scripts/sdlc.py
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    4802:def cmd_deployed(root: Path, ident: str) -> int:
    4827:def cli_deployed(root: Path, home: Path, args) -> int:
    9775:def cli_close(root: Path, home: Path, args) -> int:
    9790:def cli_retro(root: Path, home: Path, args) -> int:
    11793:def cli_closes(root: Path, home: Path, args) -> int:
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 95

Command:
    uv run --quiet --script scripts/sdlc.py record
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.15.0, 3 doc(s))

### Call 96

Command:
    git diff --stat .sdlc/setup.json && uv run --group dev pytest -q -p no:randomly tests/test_defaults.py::test_this_repos_setup_record_is_current "tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]" tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it tests/test_deploy.py 2>&1 | tail -2
Exit: 0
Output:
     .sdlc/setup.json | 1 +
     1 file changed, 1 insertion(+)
    ............................                                             [100%]
    28 passed in 17.23s

### Call 97

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 448
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/448-run-a-hosts-deploys-after-each-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 98

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/autopilot/SKILL.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/close/SKILL.md
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_config_resolution.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_skills.py
     M tests/test_status.py
     M tests/test_train.py
    ?? .sdlc/work/448-run-a-hosts-deploys-after-each-landing/
    ?? tests/test_deploy.py
    c434d591 File 2026-12-18-17

