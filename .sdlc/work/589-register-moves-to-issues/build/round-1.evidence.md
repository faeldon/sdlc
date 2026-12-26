# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3acc34a6-bed7-4ef5-b6c2-dcb1366ba111
Task: build

### Call 1

Command:
    ls .sdlc/work/589-register-moves-to-issues/ && cat .sdlc/work/589-register-moves-to-issues/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    behind. The issues backend never reads the file, so every open seed, bug and nit drops out of
    `entries`, `status`'s Next up and the factory's seed path at once.

    All the plugin offers is a warning. `leftover_register()` (`scripts/sdlc.py`) has `status` and
    `vet` say "moving them to issues is its own step (2026-12-24-21)", but there is no such step. So
    the only way over is to file each entry again by hand, under a new id. Every `After:`,
    `Groups:`, `idea:` and `fixes:` line that named the old id then breaks, and so does a held
    entry in an open change's `entries.md`.

    ## Outcome

    - **One command moves the register.** `sdlc.py register --to github`, behind one yes whose
      preview lists every open entry it moves, by id, kind and title.
    - **Every entry is filed through the issues backend** with its dated id kept in its entry marker.
      An idea or a bug gets its own issue, and a nit goes on its theme's `Nits: <theme>` issue.
      - No `After:`, `Groups:`, `idea:`, `fixes:` or `entries.md` line needs rewriting, and each
        still resolves.
      - A test files a register of each kind into a fake tracker, and `entries` on issues then
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/589-register-moves-to-issues/intent.md && ls -R .sdlc/work/589-register-moves-to-issues/runs | head; git status --short; git log --oneline -3
Exit: 0
Output:
      (`.sdlc/reports/notes/<id>.md`, uncommitted) is posted unless the person says to.

    ## Open questions

    - ~~Which skill asks the question?~~ Resolved: `/sdlc:setup register`, through a side file of its own (spec R15); the move commits through its own command, never `setup-commit`.
    - ~~Do the design notes kept beside moved entries get posted as their issues' second comment?~~ Resolved: they stay local, and `seed_notes()` reads the local file on issues (spec R14).
    - ~~Does an `[idea]` or `[bug]` an open change is building get an issue of its own?~~ Resolved: yes, like any other entry, and close retires it on issues (spec, *Edge cases*).
    - ~~What happens to an `inbox-commit` landing between the filing and the commit?~~ Resolved: the move holds the reentrant main lock from the fresh read to the commit, and in pr mode the key and the rerun's sync cover the gap (spec R5, R12).
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/589-register-moves-to-issues/
    12d6cf93 Retro reads the issue register's history
    1e0e9aec Close 585-triage-adopts-the-filed-issue
    912a2297 Triage on the issue register adopts the filed issue, never copies it

### Call 3

Command:
    cat .sdlc/work/589-register-moves-to-issues/spec.md; echo ======; cat .sdlc/work/589-register-moves-to-issues/plan.md; ls .sdlc/work/589-register-moves-to-issues/runs; cat .sdlc/work/589-register-moves-to-issues/runs/held.md 2>/dev/null | head -30
Exit: 0
Output:
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    HELD: 581, 584, 585, 586
    SINCE: 2026-12-26T02:28:56Z
    APPROVES: build
    RUN: 58cdb9303da8e172efd5759b66c2e90b0bb8c202281c193b2afcd9288fbcaff9
    RELEASED: 2026-12-26T11:23:27Z

### Call 4

Command:
    wc -l scripts/*.py tests/test_register_github.py tests/test_record_lifecycle.py tests/conftest.py skills/setup/*.md && ls tests | head -100 && echo $SDLC_CPUS
Exit: 0
Output:
    test_proposal_lifecycle.py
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
    1

### Call 5

Command:
    grep -n "def leftover_register\|def register_backend\|def register_of\|def next_entry_ids\|def seed_notes\|def cmd_inbox_commit\|def _setup_commit\|def cmd_setup_commit\|def _preview_cut\|def setup_writable\|RECORD_STEPS\|RECORD_BRANCH_RE\|def _record_pr\|class _RecordPr\|def _remake_record\|def _replayed\|def _record_text\|def _record_uncounted\|def record_said\|READ_ONLY =\|ALLOW_RULES =\|def _open_claims\|def retired_entries\|INBOX_SUBJECTS\|def inbox_path\|def _main_lock\|def trunk_refusal\|add_parser(\"inbox-commit\|add_parser(\"setup-commit\|def cmd_entries\|def _resolve_trunk\|def _base_config\|def _config_at" scripts/sdlc.py scripts/closing.py scripts/run_records.py | head -80
Exit: 0
Output:
    scripts/sdlc.py:12982:def _open_claims(home: Path) -> list[tuple[str, str]]:
    scripts/sdlc.py:13122:    actions: dict[str, list[str]] = {s: [] for s in INBOX_SUBJECTS}
    scripts/sdlc.py:13812:def _preview_cut(text: str, path: str | None) -> str:
    scripts/sdlc.py:14484:READ_ONLY = (
    scripts/sdlc.py:14489:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    scripts/sdlc.py:14953:def setup_writable(home: Path, cfg: dict) -> set[str]:
    scripts/sdlc.py:14979:def _setup_commit(home: Path, report: dict) -> int:
    scripts/sdlc.py:14997:def cmd_setup_commit(
    scripts/closing.py:45:and `_drop_record_branch()` for a record's own (`sdlc.RECORD_BRANCH_RE`): never the base's, with a
    scripts/closing.py:181:def _main_lock(home: Path) -> Iterator[None]:
    scripts/closing.py:2983:    (`sdlc.RECORD_BRANCH_RE`), or with an empty `sha` delete that branch; why not, or None. The
    scripts/closing.py:2989:    if branch == trunk or not (ours or sdlc.RECORD_BRANCH_RE.fullmatch(branch)):
    scripts/closing.py:3225:def _replayed(main: Path, commit: str, base: str, onto: str) -> tuple[str | None, str | None]:
    scripts/closing.py:4530:class _RecordPr:
    scripts/closing.py:4573:        return sdlc.RECORD_STEPS[self.of]
    scripts/closing.py:4583:def _record_pr(r: _RecordPr, refused: list[str], unfit: list[str]) -> int | None:
    scripts/closing.py:4815:def _remake_record(r: _RecordPr, commit: str, base: str) -> tuple[str, str | None]:
    scripts/closing.py:4860:def _replayed_register(
    scripts/closing.py:5123:def _record_text(r: _RecordPr) -> str:
    scripts/closing.py:5198:def _record_uncounted(r: _RecordPr) -> str | None:

### Call 6

Command:
    sed -n 4400,5260p scripts/closing.py
Exit: 0
Output:
        return None


    def _forget_release(main: Path, report: dict, keep: str | None = None) -> None:
        """Remove the release's record and its ref: a failure is said, never refused, since the release
        is over. With `keep`, release's own commit on a branch left on the remote, the ref stays on it,
        so the next proposal knows it for release's own (`_release_foreign()`)."""
        common = sdlc.git_common_dir(main)
        try:
            with _main_lock(main):
                if common:
                    (common / sdlc.RELEASE_RECORD).unlink(missing_ok=True)
        except OSError as e:
            report["proposal_left"] = f"its record couldn't be removed: {e}"
        ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
        if keep:
            sdlc._git(main, "update-ref", ref, keep)
        elif sdlc._git(main, "rev-parse", "--verify", "-q", ref):
    ...
    </persisted-output>

### Call 7

Command:
    sed -n 14940,15130p scripts/sdlc.py
Exit: 0
Output:
                    cls = "differs"
                elif bh == hh:
                    cls = "refreshed"
                elif bh == dh:
                    cls = "edited"
                else:
                    cls = "conflict"
            elif dt is not None:
                cls = "host-removed" if bh is not None else "added"
            elif base is None or bh is None:
                cls = "own"
            else:
                cls = "removed" if bh == hh else "conflict"
            out.append({"unit": key, "class": cls, "host": ht, "default": dt})
        return out


    def _apply(host_text: str, default: list[tuple[str, str]], entries: list[dict]) -> str:
        """The host doc with each proposed block taken: a refreshed one replaced, a removed one
        dropped, an added one put after the nearest block before it in the default that the host

### Call 8

Command:
    sed -n 5260,5468p scripts/closing.py; grep -n "def _ask_record\|def _refuse\b\|def _refuse(\|def _emit\|def _read_base\|def _local_ahead\|def _move_base\|def _leave_record\|def _no_rebase_merge\|def _commands_key\|def _held_here\|def _remote_tip" scripts/closing.py
Exit: 0
Output:
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("merged branches deleted", deletes, unread if deletes is None else delete),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
        _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0
    1406:def _emit(report: dict, code: int) -> int:
    2229:def _refuse(c: _Close, *why: str) -> int:
    2276:def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
    2285:def _held_here(main: Path, *shas: str | None) -> bool:
    2324:def _read_base(c: _Close) -> str | None:
    2372:def _commands_key(commands: dict, fold: dict | None = None) -> str:
    2400:def _local_ahead(c: _Close) -> list[str]:
    2434:def _no_rebase_merge(c) -> str | None:
    3049:def _move_base(c: _Close) -> str | None:
    5267:def _leave_record(r: _RecordPr, report: dict) -> None:
    5323:def _ask_record(r: _RecordPr, names: list[str]) -> int:

### Call 9

Command:
    sed -n 11500,11580p scripts/sdlc.py; sed -n 5740,5830p scripts/sdlc.py; sed -n 12925,12990p scripts/sdlc.py
Exit: 0
Output:
    @command(
        "entries",
        "the main checkout's inbox entries exactly as written; writes nothing",
        arg("ids", nargs="*", help="these entries alone, e.g. 2026-10-01-2"),
        arg("--notes", metavar="ID", help="this seed's design notes alone, wherever they are kept"),
    )
    def cli_entries(root: Path, home: Path, args) -> int:
        return cmd_entries(root, args.ids, args.notes)


    def _open_claims(home: Path) -> list[tuple[str, str]]:
        """(reference, change) for each entry an open change builds or fixes, from its `idea:` and
        `fixes:` lines, which are all that mark an entry taken: nothing edits the register for it, so
        the base branch's register shows such an entry as it was filed. A shipped change claims its
        entries until close retires them; a dropped change claims nothing, so its seed is open again
        with no edit."""
        claims = []
        for p in change_dirs(home):
            rec = load_change(p, home)

### Call 10

Command:
    sed -n 1,260p tests/test_register_github.py
Exit: 0
Output:
        _seeded(tmp_path, _holders())
        clean = sdlc.inbox_entries(root)
        held = _holders()
        held[2]["comments"].insert(1, comment())
        _seeded(tmp_path, held)
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE).unlink()
        got = sdlc.inbox_entries(root)
        if why == "more than one entry":
            clean.append({**sdlc.parse_entries(NIT.replace("01-3]", "01-9]"))[0]})
            clean.sort(key=lambda e: sdlc.register_github._order(e["id"]))
        assert got == clean
        found = sdlc.register_github.problems(root)
        assert any(why in p and "#3" in p for p in found), found
        assert any(why in p["detail"] for p in sdlc.analyze(root)["problems"])


    def test_an_entry_on_an_issue_with_no_seed_label_is_never_read() -> None:
        """R4: a member's entry comment on an issue that carries no seed label (one whose label was
        taken off, say) is no entry, whatever listing handed the issue over."""
        rg = sdlc.register_github

### Call 11

Command:
    grep -n "def gh\b\|def gh(\|def remote\|def bare\|fixture" tests/conftest.py | head -30; grep -n "leftover\|2026-12-24-21" -r tests scripts skills docs AGENTS.md plugins | grep -v "^.sdlc" | head -20
Exit: 0
Output:
    tests/test_retro.py:5505:    """344 R5: whole micro-dollars and ten-thousandths of a minute, the leftover to the largest
    tests/test_retro.py:5805:def test_the_leftover_goes_to_the_largest_remainder() -> None:
    tests/test_register_github.py:619:def test_a_leftover_file_is_named(tmp_path, gh, capsys, monkeypatch) -> None:
    tests/test_register_github.py:628:    assert any("still holds 4 entries" in p and "2026-12-24-21" in p for p in said), said
    tests/test_release_pull_request.py:1176:    said = shown["leftover"]
    tests/test_release_pull_request.py:1206:    said = _check(root, capsys)["leftover"]
    tests/test_release_pull_request.py:1269:    assert _check(root, capsys)["leftover"]["deletes"]
    tests/test_release_pull_request.py:1281:    key = _check(root, capsys)["leftover"]["approves"]
    tests/test_release_pull_request.py:1284:    said = _check(root, capsys)["leftover"]
    tests/test_release_pull_request.py:1298:    key = _check(root, capsys)["leftover"]["approves"]
    tests/test_release_pull_request.py:1308:def test_a_leftover_never_stops_a_local_release(tmp_path, fake, remote, capsys, why) -> None:
    tests/test_release_pull_request.py:1321:        assert not {"leftover", "branch_left"} & (set(shown) | set(out))
    tests/test_release_pull_request.py:1324:        assert shown["leftover"]["deletes"] is None and shown["leftover"]["command"] is None
    tests/test_release_pull_request.py:1325:        assert "couldn't read" in shown["leftover"]["why"]
    tests/test_release_pull_request.py:1338:    assert _check(root, capsys)["leftover"]
    tests/test_release_pull_request.py:1375:    said = _check(root, capsys)["leftover"]
    tests/test_release_pull_request.py:1396:    key = _check(root, capsys)["leftover"]["approves"] if deleted else None
    tests/test_release_pull_request.py:1413:def test_a_stopped_proposal_names_its_leftover(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    tests/test_release_pull_request.py:1415:    the branch a closed one left, still asks in place of that leftover, which its push replaces."""
    tests/test_release_pull_request.py:1458:def _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before) -> tuple[Path, str]:

### Call 12

Command:
    sed -n 330,760p tests/conftest.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
        monkeypatch.delenv("FAKE_GH_LAG", raising=False)
        monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
        monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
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

### Call 13

Command:
    sed -n 1,200p tests/test_record_pull_request.py; grep -n "^def \|setup" tests/test_record_pull_request.py | head -80
Exit: 0
Output:
    646:def test_a_moved_base_has_the_commit_made_again(tmp_path, fake, remote, capsys, kind) -> None:
    670:def test_one_drafted_on_an_older_base_still_goes(tmp_path, fake, remote, capsys, kind) -> None:
    686:         "setup": (".sdlc/setup.json", '{"version": "9"}\n')}  # fmt: skip
    691:def test_a_conflict_changes_nothing_and_names_the_files(
    714:def test_a_commit_somebody_pushed_is_never_overwritten(
    728:def _register(root: Path, ref: str) -> dict[str, dict]:
    736:def test_the_register_is_replayed_by_entry(tmp_path, fake, remote, capsys, first) -> None:
    761:def test_a_ranking_is_set_on_the_entry_as_it_is_now(tmp_path, fake, remote, capsys) -> None:
    779:def test_an_id_that_landed_and_left_is_never_used_again(tmp_path, fake, remote, capsys) -> None:
    793:def test_another_retrospective_landed_first(
    821:def test_a_merged_one_is_finished(tmp_path, fake, remote, capsys, kind, branch) -> None:
    843:def test_a_merge_in_another_shape_is_finished_and_said(
    858:def test_a_change_landed_while_one_waited_is_the_next_one_s(tmp_path, fake, remote, capsys) -> None:
    874:def test_a_teammate_s_open_one_is_listed_and_bounds_nothing(tmp_path, fake, remote, capsys) -> None:
    880:    _proposed(clone, "setup", capsys)
    892:def _status(root: Path, monkeypatch, capsys) -> str:
    908:def test_status_says_what_one_in_flight_waits_on(
    912:    "Retro due" and of the setup nudge, which the update hook repeats; and `readiness` gives a
    913:    setup's as `proposal`."""
    944:    assert ("Retro due" in out) is (kind == "setup")

### Call 14

Command:
    grep -n "^def \|^GITHUB\|^PR =\|^@pytest.fixture" tests/test_pull_request.py | head -60
Exit: 0
Output:
    557:def _shipped(
    582:def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    589:def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
    596:def _refs(repo: Path) -> str:
    600:def _record(root: Path) -> dict:
    605:def _line(repo: Path, ref: str) -> list[str]:
    609:def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    634:def test_its_close_commit_says_what_a_local_one_does(
    665:def test_the_pull_request_says_what_check_showed(
    693:def _filed(fake, *numbers: int) -> None:
    701:def _says(tree: Path, branch: str, file: str, text: str) -> None:
    710:def _states(fake) -> dict[int, str]:
    722:def test_the_prose_closes_nothing(tmp_path, fake, remote, capsys, monkeypatch, file, text) -> None:
    737:def test_what_the_change_closes_still_closes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    751:def test_a_body_over_github_s_limit_is_cut() -> None:
    761:def _refused(root, capsys, monkeypatch, fake, *said: str) -> dict:
    774:def test_a_tracker_with_no_pull_requests_is_named(tmp_path, fake, capsys, monkeypatch) -> None:
    782:def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    795:def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    802:def test_a_repo_without_rebase_merge_is_refused(

### Call 15

Command:
    sed -n 33,70p tests/test_pull_request.py; sed -n 192,230p tests/test_pull_request.py; sed -n 545,610p tests/test_pull_request.py; grep -n "def _merge\|def _teammate\|def _push_theirs" -A22 tests/test_pull_request.py | head -90
Exit: 0
Output:
    1155-    clone = tmp_path / "github"
    1156-    if not clone.exists():
    1157-        _git(tmp_path, "clone", "-q", str(bare), str(clone))
    1158-    _git(clone, "fetch", "-q", "origin")
    1159-    _git(clone, "checkout", "-q", "-B", "main", "origin/main")
    1160-    env = {**os.environ, "GIT_COMMITTER_NAME": "GitHub", "GIT_COMMITTER_EMAIL": "g@example.com",
    1161-           "GIT_COMMITTER_DATE": "2027-01-05T09:00:00+00:00"}  # fmt: skip
    1162-
    1163-    def run(*args: str) -> None:
    1164-        subprocess.run(["git", "-C", str(clone), *args], check=True, env=env, capture_output=True)
    1165-
    1166-    head = _git(clone, "rev-parse", f"origin/{branch}")
    1167-    if how == "rebase":
    1168-        for sha in _git(clone, "rev-list", "--reverse", f"main..{head}").splitlines():
    1169-            run("cherry-pick", "--allow-empty", sha)
    1170-    elif how == "squash":
    1171-        run("merge", "--squash", "-q", head)
    1172-        run("commit", "-q", "-m", f"{branch} (#1)")
    1173-    else:
    1174-        run("merge", "-q", "--no-ff", "-m", f"Merge {branch}", head)

### Call 16

Command:
    grep -n "RECORD_LIFECYCLES\|RECORD_LIFECYCLE\b" scripts/*.py tests/*.py | head; grep -n "RECORD_LIFECYCLES = " -A30 scripts/run_records.py
Exit: 0
Output:
    1735-    """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
    1736-    of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
    1737-    for k in reversed(_patch_asked(folder)):
    1738-        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    1739-        if _vouched_record(folder, name["ask"], ledger) is None:
    1740-            continue
    1741-        return {"round": k, **_patch_end(folder, name, ledger)}
    1742-    return None
    1743-
    1744-
    1745-def _patch_asked(folder: Path) -> list[int]:
    1746-    """Every patch round an ask record names, in order, vouched or not."""
    1747-    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    1748-    return sorted(int(m.group(1)) for m in found if m)
    1749-
    1750-
    1751-def _patch_end(folder: Path, name: dict[str, str], ledger: Path | None) -> dict:
    1752-    """How a patch round whose records are `name` stands, `{state, why}`: `done` with a vouched
    1753-    done record, `stopped` with a vouched stop record (its `WHY:`), else `running`."""
    1754-    if _vouched_record(folder, name["done"], ledger) is not None:

### Call 17

Command:
    cat skills/setup/SKILL.md; cat skills/setup/pull-request.md | head -40
Exit: 0
Output:
    push didn't finish), `merged`, `closed`, or `null` (it stopped before its pull request opened), and
    `pr` is the pull request: `url`, `approvals`, `checks`, whether `auto_merge` is on and `why` it isn't.
    Say any refusal, with the way on it gives, and stop.

    With `state` `closed`, or `land` no longer `pr`, that one is over: go on with setup, and Step 4 names
    where its text stays. Otherwise take it one step further, report as Step 6 says here, and stop:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit
    ```

    An earlier yes covers that step while `asks` is `false`. With `asks` `true`, first ask its `question`,
    word for word, in the dialog Step 4 describes, its `preview` on the yes; after a yes, run it with
    `--approved` and the `approves` printed beside that question.

    ## Step 4

    `<commit>` is the JSON's `commits`, word for word, in place of `commit them as "<subject>"`. Its yes
    covers this run and the later ones that bring the same refresh in. With `behind`, give the
    `git pull --ff-only` it names before asking: a refresh drafted on old files may conflict.

### Call 18

Command:
    sed -n 1680,1726p scripts/run_records.py; sed -n 1,80p tests/test_record_lifecycle.py
Exit: 0
Output:
        number = entry.get("number")
        said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
        tip = pr._git(root, "ls-remote", "origin", "refs/heads/main").split()[0]
        moved = tip != entry["base"] or sdlc.record_unfinished(entry)
        return sdlc.run_records.record_state(entry, said.get("state"), moved)


    # ---------------------------------------------------------------- the reader and the moves


    @both
    @pytest.mark.parametrize("state", STATES)
    def test_a_record_put_in_a_state_reads_as_it(host, kind, state) -> None:
        """R8: each declared state, built from a real record, remote and pull request."""
        assert _state(host(kind, state), kind) == state


    @pytest.mark.parametrize(
        "entry, answer, moved, state",
        [

### Call 19

Command:
    sed -n 80,403p tests/test_record_lifecycle.py
Exit: 0
Output:
        assert not wrong, "\n".join(wrong)
        assert _kept(root) == before


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out() -> None:
        """R8: every function in the scripts that reads a record's state is listed, and none that no
        longer does. The finder is shown to catch a sample, and to leave a release's alone."""
        sample = (
            "def asked(home):\n    return record_proposals(home)\n"
            "def went(r: _RecordPr):\n    return r.stands == 'stale'\n"
            "def first(r: _RecordPr):\n    return r.fresh\n"
            "def other(r: _ReleasePr):\n    return r.fresh\n"
        )
        assert lifecycles.found_in("closing", sample, _reads) == {
            "closing.asked", "closing.went", "closing.first",
        }  # fmt: skip
        found = lifecycles.found_in_scripts(_reads)
        left = lifecycles.unlisted(found, READERS, OF_ONE_KIND, PASSES_ON)
        assert not left, "\n".join(left)

### Call 20

Command:
    grep -n "leftover_register\|record_said(\|def _base_land\|def _setup_proposed\|RECORD_STEPS\|record_proposals(" scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/closing.py:4[5-9]\|^scripts/closing.py:5[0-2]"; sed -n 13812,13830p scripts/sdlc.py; sed -n 3149,3200p scripts/sdlc.py; sed -n 14484,14492p scripts/sdlc.py
Exit: 0
Output:
    ) -> tuple[Path | None, str | None]:
        """Make the change's worktree and branch, both `name`, from `base`: (path, None) or
        (None, why). With `made`, the branch is there already and is taken as it is. Branched from
        `base` rather than from whatever this checkout has out, which is how one change ends up inside
        another's branch. Under .claude/worktrees/ because that is where Claude Code keeps its own, so
        one gitignore line covers both. A path already there is refused, and keeps its number spent
        (`_worktree_highest`), so the next `new` doesn't land on it again."""
        tree = home / ".claude" / "worktrees" / name
        if tree.exists():
            return None, f"{tree} already exists"
        what = [str(tree), name] if made else ["-b", name, str(tree), base]
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
        "tune",
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    # The one Claude Code `ask` rule setup offers (428): `new` opens a change, and a public issue with
    # it on a tracker, so a host that says yes is asked before each, even inside `/sdlc:intent`, whose
    # grant an `ask` rule outlasts. Only on the host's yes, into `permissions.ask`; never an allow rule.

### Call 21

Command:
    sed -n 3000,3030p scripts/sdlc.py; sed -n 16700,16740p scripts/sdlc.py; grep -n "retro_said\|setup_said\|_setup_proposed(" scripts/sdlc.py | head; sed -n 795,822p scripts/sdlc.py
Exit: 0
Output:
        at = _config_at(home, f"refs/heads/{trunk}") if trunk else None
        return at["git"]["land"] if at else LAND_MODES[0]


    def _resolve_docs(root: Path, cfg: dict, chosen: set[str]) -> dict:
        """With no CLAUDE.md, the policy is an AGENTS.md if there is one, unless the host set
        `docs.policy` (`chosen`). Every reader takes `cfg["docs"]`, so this is the one place it is
        decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
        `git.push`'s default, which follows the tracker."""
        agents_only = not (root / "CLAUDE.md").is_file() and (root / "AGENTS.md").is_file()
        if "policy" not in chosen and agents_only:
            cfg["docs"]["policy"] = "AGENTS.md"
        cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
        if cfg["git"]["push"] is None:
            cfg["git"]["push"] = list(PUSH_POINTS) if cfg["archive"]["target"] == "github" else []
        cfg["release"]["units"] = _resolve_units(cfg)
        return cfg


    def _resolve_trunk(root: Path, given: str | None) -> tuple[str | None, str]:

### Call 22

Command:
    sed -n 16460,16490p scripts/sdlc.py; sed -n 600,660p tests/test_register_github.py; grep -n "def repo_slug\|def _repo_of\|owner\b.*name\|def unavailable\|def holders\|def nwo\|def _nwo\|repo_name" scripts/trackers/github.py | head -20
Exit: 0
Output:
            (i["title"], i["state"], sorted(_labels(i)), [c["body"] for c in i["comments"]], i["body"])
            for i in state["issues"] if i["number"] != change
        )  # fmt: skip


    def _register_writes(state: dict, change: int) -> list[str]:
        """Every write to a holder, the change's own issue's left out."""
        own = (str(change), f"https://github.com/o/r/issues/{change}")
        return sorted(str(c) for c in _writes(state) if c[2:3] and c[2] not in own)


    92:# A repo's path in a remote, `owner/name`, and a remote whose URL says github.com itself.
    115:    "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
    235:    def unavailable(self) -> str | None:
    378:            "api", "graphql", "-F", "owner={owner}", "-F", "name={repo}",
    531:        """The remote of this checkout that fetches from `repo` (`owner/name`) on GitHub: one whose
    541:        """The `owner/name` of a remote whose URL says github.com, else None."""
    546:        """The `owner/name` of a remote whose host is an SSH alias of GitHub's, else None."""
    861:    def holders(
    1090:        """`owner/name` from a manifest's `repository`, or None when it isn't a repo on GitHub."""

### Call 23

Command:
    sed -n 85,110p scripts/trackers/github.py; sed -n 200,260p scripts/trackers/github.py; sed -n 525,560p scripts/trackers/github.py; grep -n "    def [a-z]" scripts/trackers/github.py | head -60
Exit: 0
Output:
    997:    def edit_comment(self, comment: int, body: str) -> str | None:
    1007:    def edit_holder(
    1028:    def block(self, number: int, by: int) -> str | None:
    1039:    def close_holder(self, number: int, reason: str) -> str | None:
    1046:    def dangling(
    1056:    def open_numbers(self, limit: int = 1000) -> set[int] | None:
    1061:    def open_marks(self, limit: int = 1000) -> dict[int, dict] | None:
    1089:    def repo_of(cls, url: str | None) -> str | None:
    1095:    def new_issue_url(repo: str) -> str:
    1098:    def upstream_unavailable(self) -> str | None:
    1107:    def login(self) -> str | None:
    1113:    def find_issue(self, repo: str, marker: str) -> tuple[dict | None, str | None]:
    1131:    def file_issue(self, repo: str, title: str, body: str) -> tuple[int | None, str, str | None]:
    1144:    def titles(self, numbers: list[int]) -> list[dict]:
    1181:    def mark(
    1219:    def unmark(self, number: int, comment: str, marker: str) -> str | None:
    1234:    def needs_info(self, number: int, comment: str) -> str | None:
    1401:    def sync(self, change: dict) -> dict:
    1555:    def closed_by(message: str) -> list[int]:
    1565:    def archive(self, change: dict) -> tuple[str | None, str | None]:

### Call 24

Command:
    sed -n 2276,2440p scripts/closing.py; sed -n 3040,3070p scripts/closing.py
Exit: 0
Output:
        every write to it."""
        with _main_lock(c.main):
            if sdlc._git(c.main, "rev-parse", c.trunk) == c.tip:
                return None
            return sdlc._git_err(c.main, "merge", "--ff-only", "-q", c.tip)


    def _rebased(c: _Close) -> tuple[str, str | None]:
        """(the change's commit on top of the base branch, why not): rebased in its own worktree when
        the base has moved, as `cmd_base()` does it, and put back when it conflicts or when nothing of
        it is left to propose."""
        before = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
        if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, before) is not None:
            return before, None
        if err := sdlc._git_err(c.tree, "rebase", "-q", c.tip):
            both = (sdlc._git(c.tree, "diff", "--name-only", "--diff-filter=U") or "").splitlines()
            sdlc._git_err(c.tree, "rebase", "--abort")
            if c.entry:
                _save(c, seen={**(c.entry.get("seen") or {}), "problem": "conflict"})
            return "", (

### Call 25

Command:
    sed -n 12053,12120p scripts/sdlc.py; grep -n "def register_edits" -A30 scripts/sdlc.py | head -50; grep -n "def _main_lock" -A25 scripts/closing.py
Exit: 0
Output:
    187-    lock = _lock_path(home)
    188-    depth, key = _lock_depth(), str(lock)
    189-    if depth.get(key, 0):
    190-        depth[key] += 1
    191-        try:
    192-            yield
    193-        finally:
    194-            depth[key] -= 1
    195-        return
    196-    lock.parent.mkdir(parents=True, exist_ok=True)
    197-    fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    198-    try:
    199-        _lock(fd)
    200-        depth[key] = 1
    201-        try:
    202-            yield
    203-        finally:
    204-            depth[key] = 0
    205-            _unlock(fd)
    206-    finally:

### Call 26

Command:
    grep -n "_BASE_CONFIGS" -r scripts tests | head; sed -n 255,330p tests/conftest.py; grep -n "def filed_notes\|def read_notes" -A12 scripts/sdlc.py | head -40
Exit: 0
Output:
        monkeypatch.setenv("SDLC_NO_CPU_READING", "1")
    12664:def filed_notes(home: Path, ident: str) -> Path:
    12665-    """Where seed `ident`'s notes are. `ident` is always a register id (`ENTRY_ID_RE`): the
    12666-    register's own, or one `seeds_named()` read."""
    12667-    return home / run_records.FILED_NOTES / f"{ident}.md"
    12668-
    12669-
    12670:def read_notes(path: Path) -> str:
    12671-    """The notes at `path`, every byte kept, a line ending or a byte that isn't UTF-8 included;
    12672-    "" when there are none."""
    12673-    if not path.is_file():
    12674-        return ""
    12675-    return path.read_bytes().decode("utf-8", errors="surrogateescape")
    12676-
    12677-
    12678-def write_notes(path: Path, text: str) -> None:
    12679-    """Write notes `read_notes()` read, byte for byte, by a file beside `path` and `os.replace()`,
    12680-    so a write that stops leaves what was there: no history has a copy. Raises `OSError`."""
    12681-    path.parent.mkdir(parents=True, exist_ok=True)
    12682-    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")

### Call 27

Command:
    sed -n 1,60p tests/test_modules.py | head -80; grep -n "RECORD_LIFECYCLES\|SETUP_RECORD" tests/*.py | grep -v test_record_lifecycle; grep -n "setup-commit\|retro-commit" docs/FEATURES.md docs/PROCESS.md tests/test_feature_map.py | head
Exit: 0
Output:
        "_LOCK_DEPTH",
        "LOCK_HELD_ENV",
        "LOCK_RELEASE_ENV",
        "RELEASE_LINE",
        "_inherited",
        "_hand_back",
        "_lock_depth",
        "_main_lock",
        "_inherit_lock",
    tests/test_retro_hosts.py:770:    assert sdlc.retro.SETUP_RECORDED_NOTE in section and "behind" not in section
    docs/FEATURES.md:253:- **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in
    docs/PROCESS.md:22:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit<br/>writes: .sdlc/config.toml, the process and review docs, with
    docs/PROCESS.md:94:  retro["/sdlc:retro<br/>calls: config, retro, entries, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
    docs/PROCESS.md:312:Where the base branch's `[git] land` is `"pr"`, the record `retro-commit` keeps of the one
    docs/PROCESS.md:315:run stopped part way: `retro-commit` then makes its commit again. `merged` and `closed` are GitHub's
    docs/PROCESS.md:316:word. `retro-commit` brings a merged one into the base branch here and is done with it. A closed one
    docs/PROCESS.md:326:    [*] --> proposed: retro-commit
    docs/PROCESS.md:327:    stale --> proposed: retro-commit
    docs/PROCESS.md:334:    merged --> [*]: retro-commit
    docs/PROCESS.md:335:    closed --> [*]: retro-commit

### Call 28

Command:
    grep -n "def test" tests/test_feature_map.py | head -30; sed -n 300,345p docs/PROCESS.md; grep -n "SETUP_RECORD\|RECORD_LIFECYCLES\|lifecycle" tests/test_feature_map.py | head
Exit: 0
Output:
        [*] --> proposed: retro-commit
        stale --> proposed: retro-commit
        proposed --> stale: by hand
        proposed --> merged: by hand
        stale --> merged: by hand
        proposed --> closed: by hand
        stale --> closed: by hand
        closed --> proposed: by hand
        merged --> [*]: retro-commit
        closed --> [*]: retro-commit
    ```

    ### A setup refresh's pull request: `SETUP_RECORD_LIFECYCLE`

    The same states and moves for what setup wrote, one at a time and beside any retrospective's, with
    `setup-commit` in `retro-commit`'s place. It is `proposed` while it waits, `stale` once the base
    branch moved or a run stopped, and `merged` or `closed` when GitHub says so.

    ```mermaid
    stateDiagram-v2

### Call 29

Command:
    grep -rn "PROCESS.md" tests/*.py | grep -i "lifecycle\|diagram\|mermaid" | head; grep -n "RECORD_LIFECYCLE\|_LIFECYCLE\b" tests/lifecycles.py tests/test_lifecycles.py 2>/dev/null | head
Exit: 0
Output:
    tests/test_lifecycles.py:148:    """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
    tests/test_lifecycles.py:150:    text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
    tests/test_lifecycles.py:159:        f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
    tests/lifecycles.py:34:    return {name: value for name, value in vars(records).items() if name.endswith("_LIFECYCLE")}
    tests/test_lifecycles.py:2:a sample table can be wrong; and the rule every `_LIFECYCLE` table in `run_records.py` keeps."""
    tests/test_lifecycles.py:140:    """R2: every table in `run_records.py`, found by its `_LIFECYCLE` suffix, names only states it

### Call 30

Command:
    sed -n 120,200p tests/test_lifecycles.py; sed -n 20,60p tests/lifecycles.py
Exit: 0
Output:
    def commands(table: dict) -> list[str]:
        """The commands the table's transitions name, `by hand` aside, in the table's order."""
        named = (by for _, _, by in table["transitions"] if by != BY_HAND)
        return list(dict.fromkeys(named))


    def guards(table: dict) -> dict[str, tuple]:
        return {key: value for key, value in table.items() if key not in SHAPE}


    # ---------------------------------------------------------------- the declaration


    def registered(script) -> dict[str, set[str]]:
        """Each command `script` registers, with every flag and argument its parser takes."""
        found = {}
        for name, command in script.COMMANDS.items():
            taken = set()
            for spec in command.specs:

### Call 31

Command:
    uv run --group dev pytest -q tests/test_register_move.py 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_register_move.py::test_the_config_edit_keeps_every_other_byte[replaced]
    FAILED tests/test_register_move.py::test_a_config_edit_that_would_say_more_is_refused[dotted]
    FAILED tests/test_register_move.py::test_a_config_edit_that_would_say_more_is_refused[inline]
    FAILED tests/test_register_move.py::test_a_config_edit_that_would_say_more_is_refused[unparsed]
    6 failed in 3.31s

### Call 32

Command:
    sed -n 1,80p scripts/sdlc.py | grep -n "^import\|^from"; grep -n "^HOST_DIR\|^INBOX =\|^MANIFEST\b\|^MANIFEST =" scripts/sdlc.py
Exit: 0
Output:
    58:import shlex
    59:import shutil
    60:import subprocess
    61:import sys
    62:import tempfile
    63:import threading
    64:import time
    65:import tomllib
    66:import unicodedata
    67:from collections import Counter
    68:from collections.abc import Callable, Iterable, Iterator
    69:from contextlib import contextmanager, nullcontext, suppress
    70:from datetime import UTC, date, datetime, timedelta
    71:from functools import partial
    72:from pathlib import Path, PurePosixPath, PureWindowsPath
    74:import frontmatter
    75:import yaml
    264:INBOX = "inbox.md"
    271:HOST_DIR = ".sdlc"
    14778:MANIFEST = f"{HOST_DIR}/setup.json"

### Call 33

Command:
    uv run --group dev pytest -q tests/test_register_move.py 2>&1 | tail -5
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed in 0.94s

### Call 34

Command:
    uv run --group dev pytest -q "tests/test_register_move.py::test_the_config_edit_keeps_every_other_byte" 2>&1 | grep -E "assert|passed|failed" | head -5
Exit: 0
Output:
    >       assert why is None and made == wanted
    E       assert (None is None and '# ours\r\n[a...push = []\r\n' == '# ours\r\n[a...push = []\r\n'
    1 failed, 2 passed in 1.12s

### Call 35

Command:
    grep -n "def test" tests/test_modules.py | head -30; grep -n "def _status_entries" -A12 scripts/sdlc.py; grep -n "def change_dirs" -A15 scripts/sdlc.py | head -20
Exit: 0
Output:
    7816-            str(tree),
    7817-            "status",
    7818-            "--porcelain",
    7819-            "-z",
    1537:def change_dirs(root: Path) -> list[Path]:
    1538-    """Every change folder this checkout can see: its own `.sdlc/work/`, the main checkout's, and
    1539-    each change worktree's own folder, `.sdlc/work/<branch>/`, one stopped mid-rebase included
    1540-    (`_change_trees()`). Only that one from a worktree: it also holds whatever `main` had when it
    1541-    was made, and those copies would read as the same change twice. A name found twice counts
    1542-    once, the copy on its own branch winning. Skips non-conforming names."""
    1543-    found: dict[str, Path] = {}
    1544-    for base in (work_dir(main_root(root)), work_dir(root)):
    1545-        if base.is_dir():
    1546-            found |= {p.name: p for p in base.iterdir() if p.is_dir() and DIR_RE.match(p.name)}
    1547-    for tree, branch in _change_trees(root):
    1548-        own = work_dir(tree) / branch
    1549-        if own.is_dir():
    1550-            found[branch] = own
    1551-    # By number, not by name: "1203-x" sorts before "142-y" as text.
    1552-    return sorted(found.values(), key=lambda p: (_number(p.name), p.name))

### Call 36

Command:
    sed -n 13030,13050p scripts/sdlc.py; grep -n "^def next_up" -A30 scripts/sdlc.py | head -45; sed -n 620,632p tests/test_modules.py; grep -n "^SDLC_NAMES\|CLOSING_NAMES\b" tests/test_modules.py | head
Exit: 0
Output:
    12359-    }  # fmt: skip
    12360-    for e in ideas:
    12361-        states.setdefault(e["title"], _seed_state(e, open_titles, building))
    def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
        """R1, R2: each named entry is defined in the module and not in the script, so the module's
        path in `[review] sensitive` names the code."""
        assert module.exists(), f"{module.name} is missing"
        in_script = names & _defined(_tree(script))
        missing = names - _defined(_tree(module))
        assert not in_script, f"{script.name} still defines {sorted(in_script)}"
        assert not missing, f"{module.name} lacks {sorted(missing)}"


    def test_close_push_and_the_lock_live_in_closing() -> None:
        """R1, by its own name."""
        test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)
    44:CLOSING_NAMES = {
    475:        CLOSING_NAMES,
    601:        pytest.param(SDLC_PY, CLOSING_PY, CLOSING_NAMES, id="closing"),
    632:    test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)

### Call 37

Command:
    sed -n 12362,12420p scripts/sdlc.py | grep -n "return\|\"ideas\"\|out\[" | head; grep -n "def _status(" -A12 tests/test_register_github.py
Exit: 0
Output:
    19:        return walked[0]
    43:        return seed_command(rows, factory, ignored, drafts)
    47:        return SETUP_COMMAND if ignored else f"/sdlc:intent pay down the [{theme}] nits"
    56:        return row | {"command": command([row])}
    59:        return f"bug {e['fields'].get('Severity') or '?'}" if is_bug(e) else "idea"
    583:def _status(root: Path, capsys, monkeypatch) -> str:
    584-    monkeypatch.chdir(root)
    585-    monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
    586-    capsys.readouterr()
    587-    assert sdlc.main() == 0
    588-    return capsys.readouterr().out
    589-
    590-
    591-def test_register_cache(tmp_path, gh, capsys, monkeypatch) -> None:
    592-    """Readers that only show serve the copy for `REGISTER_EVERY` seconds; a failed read keeps it,
    593-    and `status` says how old it is and why; every write reads GitHub fresh and refuses."""
    594-    root = _repo(tmp_path)
    595-    _seeded(tmp_path, _holders())

### Call 38

Command:
    cat >> tests/test_register_move.py <<'EOF'


    # ---------------------------------------------------------------- a local move: its helpers

    REGISTER = ".sdlc/work/inbox.md"
    CONFIG = ".sdlc/config.toml"
    IDS = ["2026-12-01-1", "2026-12-01-2", "2026-12-01-3", "2026-12-01-4"]


    def _local(tmp_path: Path, text: str | None = rg.FILE_TEXT, **repo) -> Path:
        """A repo on the GitHub tracker, its register a file on `main` holding `text`, and the fake
        GitHub holding no issue."""
        root = rg._repo(tmp_path, repo.pop("backend", "file"), **repo)
        if text is not None:
            (root / REGISTER).parent.mkdir(parents=True, exist_ok=True)
            (root / REGISTER).write_text(text, encoding="utf-8", newline="\n")
            rg._git(root, "add", "-A")
            rg._git(root, "commit", "-q", "-m", "the register")
        rg._seeded(tmp_path, [])
        return root


    def _move(root: Path, capsys, **flags) -> tuple[int, dict]:
        """`register --to github`, as setup's side file runs it."""
        capsys.readouterr()
        code = sdlc.cmd_register_move(root, "github", **flags)
        return code, json.loads(capsys.readouterr().out)


    def _check(root: Path, capsys) -> dict:
        code, out = _move(root, capsys, check_only=True)
        assert code == 0, out
        return out


    def _yes(root: Path, capsys) -> dict:
        """The run a yes covers: `--check`, then the run, given the key its question named."""
        code, out = _move(root, capsys, approved=_check(root, capsys)["approves"])
        assert code == 0, out
        return out


    def _sends(root: Path) -> dict:
        path = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


    def _markers(state: dict) -> list[str]:
        """Every entry marker the fake GitHub holds, once per comment that holds one."""
        found = []
        for issue in state["issues"]:
            for c in issue["comments"]:
                m = sdlc.register_github.MARK_RE.match(c["body"].partition("\n")[0])
                if m and m.group(1) == "entry":
                    found.append(m.group(2))
        return sorted(found)


    def _kept(root: Path) -> tuple[str, str]:
        return rg._git(root, "rev-parse", "HEAD"), rg._git(root, "status", "--porcelain")


    # ---------------------------------------------------------------- R1, R2


    def test_the_check_lists_every_entry_and_writes_nothing(tmp_path, gh, capsys) -> None:
        """R1: every entry, where it goes and what is done with it; nothing written but the reading."""
        root = _local(tmp_path)
        before = _kept(root)
        out = _check(root, capsys)
        assert rg._writes(gh()) == [] and _kept(root) == before
        assert not (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).exists()
        assert [(e["id"], e["kind"], e["goes"], e["action"]) for e in out["entries"]] == [
            (IDS[0], "idea", "own issue", "file"), (IDS[1], "bug", "own issue", "file"),
            (IDS[2], "nit", "Nits: docs", "file"), (IDS[3], "nit", "Nits: docs", "file"),
        ]  # fmt: skip
        assert out["entries"][0]["title"] == "Reopen drafts"
        assert out["already"] == [] and out["notes"] == [] and out["refusals"] == []
        assert '+backend = "issues"' in out["config"] and '-backend = "file"' in out["config"]
        assert out["land"] == "local" and out["subject"] == sdlc.MOVE_SUBJECT
        assert out["question"].endswith("? (yes / no)") and out["approves"] and out["preview"]


    def test_the_preview_says_where_entries_go_and_who_reads_them(tmp_path, gh, capsys) -> None:
        """R2: the repo, that each entry is a comment anyone who sees the repo reads, that the local
        notes stay; cut past 40 lines, naming where the rest is."""
        root = _local(tmp_path)
        shown = _check(root, capsys)["preview"]
        assert "o/r" in shown and "everyone, if it is public" in shown
        assert "comment" in shown and "readable by anyone who can see" in shown
        assert "design notes kept locally stay local" in shown.lower() and "nothing posts" in shown
        assert all(i in shown for i in IDS)
        many = "# Register\n" + "".join(
            f"\n## [2026-12-02-{n}] [idea] Seed {n}\n\nWhy {n}.\n" for n in range(1, 61)
        )
        root = _local(tmp_path / "many", many)
        lines = _check(root, capsys)["preview"].splitlines()
        assert len(lines) == sdlc.PREVIEW_LINES + 1
        assert lines[-1].startswith("… ") and "--check" in lines[-1]


    # ---------------------------------------------------------------- R3, R4


    def _from_a_worktree(root: Path, tmp_path: Path, monkeypatch) -> Path:
        tree = root / ".claude" / "worktrees" / "001-thing"
        rg._git(root, "worktree", "add", "-q", "-b", "001-thing", str(tree))
        return tree


    def _off_the_base(root: Path, tmp_path: Path, monkeypatch) -> Path:
        rg._git(root, "checkout", "-q", "-b", "other")
        return root


    def _dirty(root: Path, tmp_path: Path, monkeypatch) -> Path:
        (root / ".gitignore").write_text("changed\n", encoding="utf-8")
        return root


    def _unreadable(root: Path, tmp_path: Path, monkeypatch) -> Path:
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        return root


    def _clashing(root: Path, tmp_path: Path, monkeypatch) -> Path:
        held = rg._holders()
        held[0]["comments"][0]["body"] = sdlc.register_github.entry_comment(
            IDS[0], rg.IDEA.replace("Reopen drafts", "Someone else's")
        )
        rg._seeded(tmp_path, held[:1])
        return root


    def _too_long(root: Path, tmp_path: Path, monkeypatch) -> Path:
        text = rg.FILE_TEXT.replace("closed.\n", "closed.\n" + "x" * 20001 + "\n", 1)
        (root / REGISTER).write_text(text, encoding="utf-8")
        rg._git(root, "commit", "-q", "-am", "a long one")
        return root


    REFUSED = {
        "not-github": (None, "archive.target"),
        "on-issues": (None, "already"),
        "dirty": (_dirty, "uncommitted"),
        "off-base": (_off_the_base, "isn't on main"),
        "worktree": (_from_a_worktree, "main checkout"),
        "unreadable": (_unreadable, "GitHub couldn't be read"),
        "clash": (_clashing, IDS[0]),
        "unreadable-back": (_too_long, IDS[0]),
    }


    @pytest.mark.parametrize("case", sorted(REFUSED))
    def test_a_refused_move_writes_nothing(tmp_path, gh, capsys, monkeypatch, case) -> None:
        """R3: each refusal, said by the check and by the run alike, before anything is filed: no
        write on GitHub, `HEAD` where it was and the checkout as it was."""
        repo = {"not-github": {"target": "none"}, "on-issues": {"backend": "issues"}}.get(case, {})
        root = _local(tmp_path, **repo)
        how, said = REFUSED[case]
        where = how(root, tmp_path, monkeypatch) if how else root
        before = _kept(root)
        for flags in ({"check_only": True}, {"approved": "any"}):
            code, out = _move(where, capsys, **flags)
            assert code == 1 and any(said in r for r in out["refusals"]), out
            assert out["question"] is None and out["approves"] is None
        assert rg._writes(gh()) == [] and _kept(root) == before
        assert not _sends(root)


    def test_a_key_from_another_register_is_refused(tmp_path, gh, capsys) -> None:
        """R4: a yes given on one register covers no other: an entry changed on the base branch since
        the check is refused before anything is written, and the check asks again."""
        root = _local(tmp_path)
        key = _check(root, capsys)["approves"]
        text = rg.FILE_TEXT.replace("Reopen drafts", "Reopen a draft")
        (root / REGISTER).write_text(text, encoding="utf-8")
        rg._git(root, "commit", "-q", "-am", "Update 2026-12-01-1")
        before = _kept(root)
        code, out = _move(root, capsys, approved=key)
        assert code == 1 and any("ask again" in r for r in out["refusals"]), out
        assert rg._writes(gh()) == [] and _kept(root) == before
        assert _check(root, capsys)["approves"] != key


    # ---------------------------------------------------------------- R5, R6, R7


    def test_a_move_files_every_entry_and_commits_once(tmp_path, gh, capsys) -> None:
        """R5: each entry under its own id, an idea and a bug on issues of their own, the nits on their
        theme's; then one commit of the two paths alone, which retires nothing."""
        root = _local(tmp_path)
        head = rg._git(root, "rev-parse", "HEAD")
        was = tomllib.loads((root / CONFIG).read_text(encoding="utf-8"))
        out = _yes(root, capsys)
        assert out["sha"] and out["refusals"] == []
        state = gh()
        assert _markers(state) == IDS
        issues = {i["title"]: i for i in state["issues"]}
        assert set(issues) == {"Reopen drafts", "Saving a draft loses its title", "Nits: docs"}
        assert issues["Reopen drafts"]["body"].startswith(f"<!-- sdlc:seed:{IDS[0]} -->")
        assert issues["Saving a draft loses its title"]["body"].startswith(f"<!-- sdlc:seed:{IDS[1]}")
        assert len([c for c in issues["Nits: docs"]["comments"]]) == 2
        assert rg._git(root, "rev-parse", "HEAD~1") == head
        assert rg._git(root, "log", "-1", "--format=%s") == sdlc.MOVE_SUBJECT
        shown = rg._git(root, "show", "--name-status", "--format=", "HEAD").splitlines()
        assert sorted(shown) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
        now = tomllib.loads((root / CONFIG).read_text(encoding="utf-8"))
        assert now == {**was, "register": {"backend": "issues"}}
        assert sdlc.retired_entries(root, "main") == []
        assert rg._git(root, "status", "--porcelain") == ""
        assert sdlc.register_of(root) is sdlc.register_github


    def test_entries_after_a_move_read_as_the_file_did(tmp_path, gh, capsys) -> None:
        """R6: `entries` on issues prints what it printed on the file, and each `After:` naming a moved
        idea or bug is its issue's "blocked by" link."""
        root = _local(tmp_path)
        before = rg._entries_out(root, capsys)
        fields = [(e["id"], e["kind"], e["title"], e["fields"]) for e in sdlc.inbox_entries(root)]
        _yes(root, capsys)
        assert rg._entries_out(root, capsys) == before
        assert [(e["id"], e["kind"], e["title"], e["fields"])
                for e in sdlc.inbox_entries(root)] == fields  # fmt: skip
        issues = {i["title"]: i for i in gh()["issues"]}
        idea = issues["Reopen drafts"]["number"]
        assert issues["Saving a draft loses its title"]["blockedBy"] == [idea]


    def _claiming(root: Path) -> None:
        """An open change, its folder in the main checkout, building the idea and fixing the bug."""
        folder = root / ".sdlc" / "work" / "007-reopen"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            f"---\nid: 007\nslug: reopen\ntier: 1\nstage: build\nidea: {IDS[0]}\n"
            f"fixes: [{IDS[1]}]\norigin: self\n---\n\n# 007 — Reopen\n",
            encoding="utf-8",
        )


    def test_a_claimed_entry_stays_claimed_after_a_move(tmp_path, gh, capsys) -> None:
        """R7: an entry an open change names on its `idea:` or `fixes:` line is still its after the
        move, and Next up says so as it did."""
        from datetime import date

        root = _local(tmp_path)
        _claiming(root)
        today = date(2026, 12, 25)

        def up() -> dict:
            return sdlc.next_up(root, sdlc.load_config(root)[0], sdlc.analyze(root, today)["holding"],
                                today)  # fmt: skip

        before = up()
        _yes(root, capsys)
        assert sorted(sdlc._open_claims(root)) == [(IDS[0], "007-reopen"), (IDS[1], "007-reopen")]
        held = {e["id"] for e in sdlc.inbox_entries(root)}
        assert {IDS[0], IDS[1]} <= held
        assert up() == before


    def test_next_entry_never_reuses_a_moved_id(tmp_path, gh, capsys) -> None:
        """R7: the next id of a moved entry's day is past every moved one, and of another day past
        none of theirs."""
        root = _local(tmp_path)
        _yes(root, capsys)
        assert sdlc.next_entry_ids(root, "2026-12-01") == ["2026-12-01-5"]
        assert sdlc.next_entry_ids(root, "2026-12-02") == ["2026-12-02-1"]


    # ---------------------------------------------------------------- R11, R13, R14


    @pytest.mark.parametrize("text", [None, "# Register\n"], ids=["no-file", "empty"])
    def test_a_move_with_no_entries_only_sets_the_key(tmp_path, gh, capsys, text) -> None:
        """R11: nothing to file, so nothing is; the commit sets the key, and takes out a tracked empty
        register."""
        root = _local(tmp_path, text)
        out = _yes(root, capsys)
        assert out["entries"] == [] and rg._writes(gh()) == []
        shown = sorted(rg._git(root, "show", "--name-status", "--format=", "HEAD").splitlines())
        assert shown == ([f"D\t{REGISTER}"] if text else []) + [f"M\t{CONFIG}"]
        assert sdlc.register_of(root) is sdlc.register_github


    def test_no_leftover_is_named_after_a_move(tmp_path, gh, capsys, monkeypatch) -> None:
        """R13: the file is gone with the move, so nothing names it."""
        root = _local(tmp_path)
        _yes(root, capsys)
        assert sdlc.leftover_register(root) is None
        assert not [p for p in sdlc.analyze(root)["problems"] if p["kind"] == "register"]
        assert "still holds" not in rg._status(root, capsys, monkeypatch)


    def test_local_notes_stay_and_are_read_after_a_move(tmp_path, gh, capsys) -> None:
        """R14: a seed's design notes are named by the check, posted nowhere, and still read by
        `entries --notes` once the register is on issues."""
        root = _local(tmp_path)
        notes = sdlc.filed_notes(root, IDS[0])
        sdlc.write_notes(notes, "Keep the draft's history.\n")
        assert _check(root, capsys)["notes"] == [IDS[0]]
        _yes(root, capsys)
        sent = [c for c in gh()["calls"] if any("<!-- sdlc:notes:" in a for a in c)]
        bodies = [c["body"] for i in gh()["issues"] for c in i["comments"]]
        assert not sent and not any("<!-- sdlc:notes:" in b for b in bodies)
        capsys.readouterr()
        assert sdlc.cmd_entries(root, [], notes=IDS[0]) == 0
        assert capsys.readouterr().out == "Keep the draft's history.\n"
    EOF
    sed -i '' 's/^import tomllib$/import json\nimport tomllib\nfrom pathlib import Path/' tests/test_register_move.py 2>/dev/null; head -20 tests/test_register_move.py
Exit: 0
Output:
    """A register moved to GitHub issues in one approved step (589): `sdlc.py register --to github`,
    which files every entry of the base branch's `.sdlc/work/inbox.md` under its own id through
    `scripts/register_github.py`, then commits the file's removal and `[register] backend = "issues"`
    as one commit, or proposes it through a pull request where `[git] land` is `"pr"`.

    GitHub is the fake `gh` in `tests/conftest.py`, and the remote the bare repo of
    `test_pull_request.py`, so these run offline."""

    from __future__ import annotations

    import json
    import tomllib
    from pathlib import Path

    import pytest
    import test_register_github as rg

    sdlc = rg.sdlc
    [This command modified 1 file you've previously read: tests/test_register_move.py. Call Read before editing.]

### Call 39

Command:
    ls tests/test_register_move.py*; grep -n "^def command\|^def arg(" -A6 scripts/sdlc.py | head -20; grep -n "^PREVIEW_LINES" scripts/sdlc.py; grep -n "def _git_err\|^def _git(" -A3 scripts/sdlc.py | head
Exit: 0
Output:
    103-def exclusive(*args: tuple, required: bool = False) -> tuple:
    104-    """A mutually exclusive group of `arg()`s, recorded for `_parser()` to make."""
    --
    108:def command(name: str, about: str, *specs: tuple):
    109-    """Register the decorated adapter as command `name`, with its help line and its arguments in
    110-    the order its parser takes them. A name registered twice is refused as the script loads."""
    111-
    112-    def register(run):
    113-        if name in COMMANDS:
    114-            raise ValueError(f"command {name!r} is registered twice")
    13859:PREVIEW_LINES = 40
    1234:def _git(root: Path, *args: str) -> str | None:
    1235-    """stdout of a git command run in `root`, or None if git is absent or the command fails. While
    1236-    `git_memo()` is open, a `keep` command's answer is kept under `(root, args)`, a failure kept
    1237-    as one, and any `write` empties the memo before it runs; with none open, git runs every
    --
    10470:def _git_err(root: Path, *args: str) -> str | None:
    10471-    """None when the git command succeeds, else what it said: never empty, since a hook can fail
    10472-    a command without a word."""
    10473-    made = subprocess.run(

### Call 40

Command:
    grep -n "^def tracker(" -A10 scripts/sdlc.py | head -14; grep -n "^def entry_kind\|^def entry_theme\|^def git_env" scripts/sdlc.py
Exit: 0
Output:
    9429:def tracker(home: Path, cfg: dict):
    9430-    """The tracker `archive.target` names, or None for `none` (or a name with no module). By path,
    9431-    not import: `uv run --script` and the tests put different directories on sys.path."""
    9432-    target = cfg["archive"]["target"]
    9433-    if target == "none" or target not in ARCHIVE_TARGETS:
    9434-        return None
    9435-    return _tracker_module(target).make(home, cfg)
    9436-
    9437-
    9438-def _tracker_module(name: str):
    9439-    """`scripts/trackers/<name>.py`, loaded by path once."""
    1327:def git_env(over: dict[str, str] | None = None) -> dict[str, str]:
    2685:def entry_kind(entry: dict) -> str:
    2702:def entry_theme(entry: dict) -> str | None:

### Call 41

Command:
    uv run --group dev pytest -q -x tests/test_register_move.py -p no:randomly 2>&1 | tail -30
Exit: 0
Output:
    ________________ test_entries_after_a_move_read_as_the_file_did ________________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-887/test_entries_after_a_move_read0')
    gh = <function gh.<locals>.<lambda> at 0x1099b6340>
    capsys = <_pytest.capture.CaptureFixture object at 0x109583e60>

        def test_entries_after_a_move_read_as_the_file_did(tmp_path, gh, capsys) -> None:
            """R6: `entries` on issues prints what it printed on the file, and each `After:` naming a moved
            idea or bug is its issue's "blocked by" link."""
            root = _local(tmp_path)
            before = rg._entries_out(root, capsys)
    >       fields = [(e["id"], e["kind"], e["title"], e["fields"]) for e in sdlc.inbox_entries(root)]
                                ^^^^^^^^^
    E       KeyError: 'kind'

    tests/test_register_move.py:287: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_register_move.py::test_entries_after_a_move_read_as_the_file_did
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 18 passed in 6.53s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_move.py")
    t = p.read_text()
    t = t.replace('''    fields = [(e["id"], e["kind"], e["title"], e["fields"]) for e in sdlc.inbox_entries(root)]
        _yes(root, capsys)
        assert rg._entries_out(root, capsys) == before
        assert [(e["id"], e["kind"], e["title"], e["fields"])
                for e in sdlc.inbox_entries(root)] == fields  # fmt: skip''', '''
        def read() -> list[tuple]:
            return [(e["id"], sdlc.entry_kind(e), e["title"], e["fields"])
                    for e in sdlc.inbox_entries(root)]  # fmt: skip

        fields = read()
        _yes(root, capsys)
        assert rg._entries_out(root, capsys) == before
        assert read() == fields''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_register_move.py -p no:randomly 2>&1 | tail -30
Exit: 0
Output:
            `entries --notes` once the register is on issues."""
            root = _local(tmp_path)
            notes = sdlc.filed_notes(root, IDS[0])
            sdlc.write_notes(notes, "Keep the draft's history.\n")
            assert _check(root, capsys)["notes"] == [IDS[0]]
            _yes(root, capsys)
            sent = [c for c in gh()["calls"] if any("<!-- sdlc:notes:" in a for a in c)]
            bodies = [c["body"] for i in gh()["issues"] for c in i["comments"]]
            assert not sent and not any("<!-- sdlc:notes:" in b for b in bodies)
            capsys.readouterr()
            assert sdlc.cmd_entries(root, [], notes=IDS[0]) == 0
    >       assert capsys.readouterr().out == "Keep the draft's history.\n"
    E       assert '' == "Keep the draft's history.\n"
    E
    E         - Keep the draft's history.

    tests/test_register_move.py:379: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_register_move.py::test_local_notes_stay_and_are_read_after_a_move
    1 failed, 24 passed in 13.93s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_local_notes_stay_and_are_read_after_a_move 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.85s

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_github.py")
    t = p.read_text()
    old = '''    assert any("still holds 4 entries" in p and "2026-12-24-21" in p for p in said), said
    '''
    new = '''    (line,) = [p for p in said if "still holds 4 entries" in p]
        assert 'set [register] backend back to "file" on main' in line, line
        assert "then run /sdlc:setup register" in line and "2026-12-24-21" not in line
    '''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_register_github.py::test_a_leftover_file_is_named 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: main's .sdlc/work/inbox.md still holds 4 entries the register on GitHub issues doesn't read: moving them to issues is its own step (2026-12-24-21)
    E       assert 'set [register] backend back to "file" on main' in "main's .sdlc/work/inbox.md still holds 4 entries the register on GitHub issues doesn't read: moving them to issues is its own step (2026-12-24-21)"
    1 failed in 0.44s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_a_leftover_file_is_named tests/test_register_move.py 2>&1 | tail -2
Exit: 0
Output:
    ..........................                                               [100%]
    26 passed in 13.88s

### Call 46

Command:
    cat >> tests/test_register_move.py <<'EOF'


    # ---------------------------------------------------------------- R8, R9


    def test_a_move_never_renames_an_entry(tmp_path, gh, capsys, monkeypatch) -> None:
        """R8: an id GitHub holds under a second comment once filing is done is refused, both comments
        named, and nothing is renamed or committed."""
        root = _local(tmp_path)
        post = sdlc.register_github._Run.post

        def twice(run, ident, text, entry):
            why = post(run, ident, text, entry)
            if ident == IDS[0]:
                state = gh()
                (holder,) = [i for i in state["issues"] if i["title"] == "Reopen drafts"]
                earlier = rg._comment(holder["number"], 7, sdlc.register_github.entry_comment(
                    IDS[0], rg.IDEA.replace("Reopen drafts", "A teammate's")))  # fmt: skip
                earlier["createdAt"] = "2026-01-01T00:0000"
                holder["comments"].insert(0, earlier)
                (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")
            return why

        monkeypatch.setattr(sdlc.register_github._Run, "post", twice)
        head = rg._git(root, "rev-parse", "HEAD")
        key = _check(root, capsys)["approves"]
        code, out = _move(root, capsys, approved=key)
        told = " ".join(out["refusals"])
        assert code == 1 and "held on GitHub twice" in told and "issuecomment-7" not in told, out
        ours = [c for i in gh()["issues"] for c in i["comments"] if "A teammate's" not in c["body"]
                and f"sdlc:entry:{IDS[0]}" in c["body"]]  # fmt: skip
        assert len(ours) == 1 and str(ours[0]["url"].rsplit("-", 1)[1]) in told
        assert "comment 7" in told
        bodies = " ".join(c["body"] for i in gh()["issues"] for c in i["comments"])
        assert "2026-12-01-5" not in bodies
        assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()


    @pytest.mark.parametrize("after", [2, 5, 9])
    def test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice(
        tmp_path, gh, capsys, monkeypatch, after
    ) -> None:
        """R9: a write that lands and loses its answer stops the move, exit 1 and no commit, the file
        still the register; the rerun, on the same yes, files nothing twice and commits."""
        root = _local(tmp_path)
        head = rg._git(root, "rev-parse", "HEAD")
        key = _check(root, capsys)["approves"]
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(after))
        code, out = _move(root, capsys, approved=key)
        assert code == 1 and any("filing stopped" in r for r in out["refusals"]), out
        assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()
        assert sdlc.register_of(root) is sdlc.register_file
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        code, out = _move(root, capsys, approved=key)
        assert code == 0, out
        assert _markers(gh()) == IDS
        assert rg._git(root, "rev-parse", "HEAD~1") == head
        assert len([i for i in gh()["issues"] if i["title"] == "Nits: docs"]) == 1


    @pytest.mark.parametrize("after", [2, 5])
    def test_a_rerun_from_another_clone_files_nothing_twice(
        tmp_path, gh, capsys, monkeypatch, after
    ) -> None:
        """R9: with no send record, as another clone has, what a stopped run filed word for word reads
        as `filed`, never as a clash, and nothing is filed twice."""
        root = _local(tmp_path)
        key = _check(root, capsys)["approves"]
        monkeypatch.setenv("FAKE_GH_FAIL_AFTER", str(after))
        assert _move(root, capsys, approved=key)[0] == 1
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER")
        (sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_SENDS).unlink()
        out = _check(root, capsys)
        assert out["approves"] == key and "filed" in [e["action"] for e in out["entries"]], out
        code, out = _move(root, capsys, approved=key)
        assert code == 0, out
        assert _markers(gh()) == IDS
        assert len([i for i in gh()["issues"] if i["title"] == "Reopen drafts"]) == 1
    EOF
    uv run --group dev pytest -q tests/test_register_move.py -k "rename or rerun" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -20
Exit: 0
Output:
    6 passed, 25 deselected in 10.25s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_a_move_never_renames_an_entry 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert (0 == 1)
    1 failed in 1.47s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "rerun" 2>&1 | grep -E "^E   |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert 1 == 0
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert 1 == 0
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert 1 == 0
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert 1 == 0

### Call 49

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "rerun or rename" 2>&1 | tail -1
Exit: 0
Output:
    6 passed, 25 deselected in 9.28s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_the_check_lists_every_entry_and_writes_nothing 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = (PosixPath('<tmp>/pytest-of-<user>/pytest-913/test_the_check_lists_every_ent0/repo/.git') / 'sdlc-register-sends.json').exists

### Call 51

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_the_preview_says_where_entries_go_and_who_reads_them 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       assert ('o/r' in "Issues on: o/r\nEach entry's text becomes a comment on an issue there, readable by anyone who can see o/r.\nDesign no...the drafts folder in the docs → Nits: docs: file\n- 2026-12-01-4 [nit] Say how long a draft is
    1 failed in 0.51s

### Call 52

Command:
    uv run --group dev pytest -q "tests/test_register_move.py::test_a_refused_move_writes_nothing[dirty]" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs'
    E           assert (0 == 1)
    1 failed in 0.58s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_a_key_from_another_register_is_refused 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', ...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert (0 == 1)
    1 failed in 1.45s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_a_move_files_every_entry_and_commits_once tests/test_register_move.py::test_no_leftover_is_named_after_a_move 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: assert ['M\t.sdlc/config.toml'] == ['D\t.sdlc/wo.../config.toml']
    E
    E         At index 0 diff: 'M\t.sdlc/config.toml' != 'D\t.sdlc/work/inbox.md'
    E         Right contains one more item: 'M\t.sdlc/config.toml'
    E         Use -v to get more diff
    E       assert 'main\'s .sdlc/work/inbox.md still holds 4 entries the register on GitHub issues doesn\'t read: to move them there, set [register] backend back to "file" on main, then run /sdlc:setup register' is None

### Call 55

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_entries_after_a_move_read_as_the_file_did 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert '## [2026-12-...ft is kept.\n' == '## [2026-12-...ft is kept.\n'
    E
    E         Skipping 171 identical leading characters in diff, use -v to show
    E         Skipping 436 identical trailing characters in diff, use -v to show

### Call 56

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "claimed or next_entry" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
            at the first write that failed, the ones before it recorded `done`."""
    E           KeyError: '2026-12-01-1'
            at the first write that failed, the ones before it recorded `done`."""
    E           KeyError: '2026-12-01-1'
    2 failed, 29 deselected in 2.03s

### Call 57

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_a_claimed_entry_stays_claimed_after_a_move 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert {'2026-12-01-...2026-12-01-2'} <= {'2026-12-01-...2026-12-01-4'}
    E
    E         Extra items in the left set:
    E         '2026-12-01-2'

### Call 58

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_next_entry_never_reuses_a_moved_id 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert ['2026-12-01-1'] == ['2026-12-01-5']
    E
    E         At index 0 diff: '2026-12-01-1' != '2026-12-01-5'
    E         Use -v to get more diff

### Call 59

Command:
    uv run --group dev pytest -q tests/test_register_move.py::test_a_move_with_no_entries_only_sets_the_key 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'local', 'entries': [], 'already': [], ...}
    E       assert 1 == 0
    1 failed, 1 passed in 1.21s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_register_move.py tests/test_register_github.py 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    .............................                                            [100%]
    101 passed in 135.61s (0:02:15)
     scripts/register_github.py    |  16 ++
     scripts/sdlc.py               | 338 +++++++++++++++++++++++++++++++++++++++++-
     tests/test_register_github.py |   4 +-
     3 files changed, 349 insertions(+), 9 deletions(-)

### Call 61

Command:
    grep -n "def _refuse" -A20 scripts/closing.py | sed -n 1,24p; grep -n "def _fitted" -A10 scripts/closing.py | head -12
Exit: 0
Output:
    2241-    return c.branch.split("-")[0]
    2242-
    2243-
    2244-# ------------------------------------------------ what it reads
    2245-
    2246-
    2247-def _tracker_refusals(c: _Close) -> list[str]:
    2248-    """What this repo lacks for a pull request, read here alone: a tracker with both methods, the
    2249-    change's number from it, and a remote. Sets `c.remote`."""
    2889:def _fitted(body: str, folder: str) -> str:
    2890-    """`body` whole, or its lines up to GitHub's limit, any fence left open closed, and a line
    2891-    naming `folder`, which holds the rest."""
    2892-    if len(body) <= sdlc.ISSUE_LIMIT:
    2893-        return body
    2894-    closing = f"\n\n*Too long for GitHub: the rest is in `{folder}/` on this branch.*\n"
    2895-    kept: list[str] = []
    2896-    room, fence = sdlc.ISSUE_LIMIT - len(closing) - 8, None
    2897-    for line in body.splitlines():
    2898-        # One line can be over the limit by itself.
    2899-        if len(line) + 1 > room:

### Call 62

Command:
    cat >> tests/test_register_move.py <<'EOF'


    # ---------------------------------------------------------------- R12: through a pull request


    @pytest.fixture
    def fake(gh, tmp_path):
        import test_pull_request as pr

        return pr.fake.__wrapped__(gh, tmp_path) if hasattr(pr.fake, "__wrapped__") else None


    def _proposing(tmp_path: Path, monkeypatch) -> Path:
        """A repo landing through pull requests, its register a file on `main` and on its remote,
        the fake GitHub holding no issue and reading the remote's branches."""
        import test_pull_request as pr

        root = pr._repo(tmp_path, pr.GITHUB + '[git]\nland = "pr"\n')
        (root / REGISTER).write_text(rg.FILE_TEXT, encoding="utf-8", newline="\n")
        rg._git(root, "add", "-A")
        rg._git(root, "commit", "-q", "-m", "the register")
        rg._git(root, "push", "-q", "origin", "main")
        rg._seeded(tmp_path, [])
        monkeypatch.setenv("FAKE_GH_REMOTE", str(pr._bare(tmp_path)))
        return root


    def _prs(tmp_path: Path) -> list[dict]:
        return json.loads((tmp_path / "gh.json").read_text(encoding="utf-8")).get("prs", [])


    def _record(root: Path) -> dict:
        return sdlc.record_proposals(root).get("register") or {}


    def test_a_move_is_proposed_on_its_own_branch(tmp_path, gh, capsys, monkeypatch) -> None:
        """R12: the entries filed, then the commit on `sdlc-register-<hex7>`, proposed into `main`;
        the local base branch and the checkout left alone, and `status` saying what it waits on."""
        import test_pull_request as pr

        root = _proposing(tmp_path, monkeypatch)
        head = rg._git(root, "rev-parse", "HEAD")
        shown = _check(root, capsys)
        assert shown["land"] == "pr" and "pull request" in shown["question"], shown
        assert shown["question"].startswith(f"{sdlc.MOVE_SUBJECT}: file 4 entries on o/r")
        assert "everyone, if it is public" in shown["preview"]
        code, out = _move(root, capsys, approved=shown["approves"])
        assert code == 0 and out["state"] == "proposed", out
        assert _markers(gh()) == IDS
        assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()
        assert rg._git(root, "status", "--porcelain") == ""
        entry = _record(root)
        assert sdlc.RECORD_BRANCH_RE.fullmatch(entry["branch"]), entry
        assert entry["branch"].startswith("sdlc-register-")
        bare = pr._bare(tmp_path)
        commit = rg._git(bare, "rev-parse", f"refs/heads/{entry['branch']}")
        assert rg._git(bare, "log", "-1", "--format=%s%x00%P", commit) == f"{sdlc.MOVE_SUBJECT}\0{head}"
        names = rg._git(bare, "show", "--name-status", "--format=", commit).splitlines()
        assert sorted(names) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
        (opened,) = _prs(tmp_path)
        assert opened["headRefName"] == entry["branch"] and opened["baseRefName"] == "main"
        said = sdlc.record_said(root, "main", "register")
        assert said["state"] == "proposed" and "/sdlc:setup register" in said["said"]
        assert f"■ Register move: {sdlc.MOVE_SUBJECT}" in rg._status(root, capsys, monkeypatch)
        assert sdlc.register_of(root) is sdlc.register_file


    def test_a_merged_move_finishes_with_no_commit(tmp_path, gh, capsys, monkeypatch) -> None:
        """R12: once GitHub merged it, a rerun brings `main` here to the remote's and forgets the
        record, making no commit; the register is then on issues, and a third run is refused."""
        import test_pull_request as pr

        root = _proposing(tmp_path, monkeypatch)
        _yes(root, capsys)
        entry = _record(root)
        sha = pr._merge(tmp_path, pr._bare(tmp_path), pr.fake.__wrapped__(gh, tmp_path)
                        if hasattr(pr.fake, "__wrapped__") else _Fake(tmp_path, gh),
                        entry["branch"])  # fmt: skip
        shown = _check(root, capsys)
        assert shown["state"] == "merged" and shown["refusals"] == [], shown
        code, out = _move(root, capsys, approved=shown["approves"])
        assert code == 0, out
        assert rg._git(root, "rev-parse", "HEAD") == sha
        assert rg._git(root, "log", "-1", "--format=%s") == sdlc.MOVE_SUBJECT
        assert not _record(root) and not (root / REGISTER).exists()
        assert sdlc.register_of(root) is sdlc.register_github
        assert [e["id"] for e in sdlc.inbox_entries(root)] == IDS
        code, out = _move(root, capsys, check_only=True)
        assert code == 1 and any("already" in r for r in out["refusals"]), out


    def test_a_proposed_move_follows_the_register_on_its_base(tmp_path, gh, capsys, monkeypatch) -> None:
        """R12: while it waits, `main` on the remote gains, changes and loses an entry. The check asks
        again; after the yes the rerun files the new one, updates the changed one, retires the one
        gone, naming the commit that took it out, and makes the commit again on that base."""
        import test_pull_request as pr
        import test_record_pull_request as rec

        root = _proposing(tmp_path, monkeypatch)
        key = _check(root, capsys)["approves"]
        assert _move(root, capsys, approved=key)[0] == 0
        new = "## [2026-12-03-1] [idea] Archive old drafts\n\nWhy it matters.\n"
        text = rg.FILE_TEXT.replace("Reopen drafts", "Reopen a closed draft").replace(rg.BUG + "\n", "")
        theirs = rec._theirs(tmp_path, pr._bare(tmp_path), {REGISTER: f"{text}\n{new}"}, "Theirs")
        rg._git(root, "fetch", "-q", "origin")
        shown = _check(root, capsys)
        assert shown["state"] == "stale" and shown["approves"] != key, shown
        actions = {e["id"]: e["action"] for e in shown["entries"]}
        assert actions == {IDS[0]: "update", IDS[1]: "retire", IDS[2]: "filed", IDS[3]: "filed",
                           "2026-12-03-1": "file"}  # fmt: skip
        code, out = _move(root, capsys, approved=shown["approves"])
        assert code == 0 and out["state"] == "proposed", out
        issues = {i["title"]: i for i in gh()["issues"]}
        assert "Archive old drafts" in issues
        assert "Reopen a closed draft" in issues["Reopen drafts"]["comments"][0]["body"]
        gone = issues["Saving a draft loses its title"]
        assert gone["state"] == "CLOSED" and gone["reason"] == "not planned"
        assert theirs[:7] in gone["comments"][0]["body"]
        assert sorted(e["id"] for e in sdlc.register_github.view(gh()["issues"] and
                      sdlc.register_github.fresh(root))["entries"]) == [
            IDS[0], IDS[2], IDS[3], "2026-12-03-1"]  # fmt: skip
        commit = rg._git(pr._bare(tmp_path), "rev-parse", f"refs/heads/{_record(root)['branch']}")
        bare = pr._bare(tmp_path)
        assert rg._git(bare, "log", "-1", "--format=%s%x00%P", commit) == f"{sdlc.MOVE_SUBJECT}\0{theirs}"
        names = rg._git(bare, "show", "--name-status", "--format=", commit).splitlines()
        assert sorted(names) == [f"D\t{REGISTER}", f"M\t{CONFIG}"]
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_move.py")
    t = p.read_text()
    t = t.replace('''import pytest
    import test_register_github as rg

    sdlc = rg.sdlc
    ''', '''import pytest
    import test_pull_request as pr
    import test_record_pull_request as rec
    import test_register_github as rg

    sdlc = rg.sdlc
    fake, remote = pr.fake, pr.remote
    ''')
    t = t.replace('''@pytest.fixture
    def fake(gh, tmp_path):
        import test_pull_request as pr

        return pr.fake.__wrapped__(gh, tmp_path) if hasattr(pr.fake, "__wrapped__") else None


    def _proposing(tmp_path: Path, monkeypatch) -> Path:
        """A repo landing through pull requests, its register a file on `main` and on its remote,
        the fake GitHub holding no issue and reading the remote's branches."""
        import test_pull_request as pr

        root''', '''def _proposing(tmp_path: Path) -> Path:
        """A repo landing through pull requests, its register a file on `main` and on its remote,
        the fake GitHub holding no issue."""
        root''')
    t = t.replace('''    rg._seeded(tmp_path, [])
        monkeypatch.setenv("FAKE_GH_REMOTE", str(pr._bare(tmp_path)))
        return root''', '''    rg._seeded(tmp_path, [])
        return root''')
    t = t.replace('''def _prs(tmp_path: Path) -> list[dict]:
        return json.loads((tmp_path / "gh.json").read_text(encoding="utf-8")).get("prs", [])


    ''', '')
    t = t.replace('''def test_a_move_is_proposed_on_its_own_branch(tmp_path, gh, capsys, monkeypatch) -> None:''',
     '''def test_a_move_is_proposed_on_its_own_branch(tmp_path, fake, remote, capsys, monkeypatch) -> None:''')
    t = t.replace('''    the local base branch and the checkout left alone, and `status` saying what it waits on."""
        import test_pull_request as pr

        root = _proposing(tmp_path, monkeypatch)''', '''    the local base branch and the checkout left alone, and `status` saying what it waits on."""
        root = _proposing(tmp_path)''')
    t = t.replace('''    assert _markers(gh()) == IDS
        assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()''', '''    assert _markers(fake()) == IDS
        assert rg._git(root, "rev-parse", "HEAD") == head and (root / REGISTER).exists()''')
    t = t.replace('''    bare = pr._bare(tmp_path)
        commit = rg._git(bare, "rev-parse", f"refs/heads/{entry['branch']}")
        assert rg._git(bare, "log", "-1", "--format=%s%x00%P", commit) == f"{sdlc.MOVE_SUBJECT}\\0{head}"
        names = rg._git(bare, "show", "--name-status", "--format=", commit).splitlines()
        assert sorted(names) == [f"D\\t{REGISTER}", f"M\\t{CONFIG}"]
        (opened,) = _prs(tmp_path)''', '''    commit = rg._git(remote, "rev-parse", f"refs/heads/{entry['branch']}")
        said = rg._git(remote, "log", "-1", "--format=%s%x00%P", commit)
        assert said == f"{sdlc.MOVE_SUBJECT}\\0{head}"
        names = rg._git(remote, "show", "--name-status", "--format=", commit).splitlines()
        assert sorted(names) == [f"D\\t{REGISTER}", f"M\\t{CONFIG}"]
        (opened,) = fake()["prs"]''')
    t = t.replace('''def test_a_merged_move_finishes_with_no_commit(tmp_path, gh, capsys, monkeypatch) -> None:''',
     '''def test_a_merged_move_finishes_with_no_commit(tmp_path, fake, remote, capsys) -> None:''')
    t = t.replace('''    record, making no commit; the register is then on issues, and a third run is refused."""
        import test_pull_request as pr

        root = _proposing(tmp_path, monkeypatch)
        _yes(root, capsys)
        entry = _record(root)
        sha = pr._merge(tmp_path, pr._bare(tmp_path), pr.fake.__wrapped__(gh, tmp_path)
                        if hasattr(pr.fake, "__wrapped__") else _Fake(tmp_path, gh),
                        entry["branch"])  # fmt: skip''', '''    record, making no commit; the register is then on issues, and a third run is refused."""
        root = _proposing(tmp_path)
        _yes(root, capsys)
        sha = pr._merge(tmp_path, remote, fake, _record(root)["branch"])''')
    t = t.replace('''def test_a_proposed_move_follows_the_register_on_its_base(tmp_path, gh, capsys, monkeypatch) -> None:''',
    '''def test_a_proposed_move_follows_the_register_on_its_base(tmp_path, fake, remote, capsys) -> None:''')
    t = t.replace('''    gone, naming the commit that took it out, and makes the commit again on that base."""
        import test_pull_request as pr
        import test_record_pull_request as rec

        root = _proposing(tmp_path, monkeypatch)''', '''    gone, naming the commit that took it out, and makes the commit again on that base."""
        root = _proposing(tmp_path)''')
    t = t.replace('''    theirs = rec._theirs(tmp_path, pr._bare(tmp_path), {REGISTER: f"{text}\\n{new}"}, "Theirs")''',
    '''    theirs = rec._theirs(tmp_path, remote, {REGISTER: f"{text}\\n{new}"}, "Theirs")''')
    t = t.replace('''    issues = {i["title"]: i for i in gh()["issues"]}
        assert "Archive old drafts" in issues''', '''    issues = {i["title"]: i for i in fake()["issues"]}
        assert "Archive old drafts" in issues''')
    t = t.replace('''    assert sorted(e["id"] for e in sdlc.register_github.view(gh()["issues"] and
                      sdlc.register_github.fresh(root))["entries"]) == [
            IDS[0], IDS[2], IDS[3], "2026-12-03-1"]  # fmt: skip
        commit = rg._git(pr._bare(tmp_path), "rev-parse", f"refs/heads/{_record(root)['branch']}")
        bare = pr._bare(tmp_path)
        assert rg._git(bare, "log", "-1", "--format=%s%x00%P", commit) == f"{sdlc.MOVE_SUBJECT}\\0{theirs}"
        names = rg._git(bare, "show", "--name-status", "--format=", commit).splitlines()''', '''    seen = sdlc.register_github.view(sdlc.register_github.fresh(root))["entries"]
        assert sorted(seen) == [IDS[0], IDS[2], IDS[3], "2026-12-03-1"]
        commit = rg._git(remote, "rev-parse", f"refs/heads/{_record(root)['branch']}")
        said = rg._git(remote, "log", "-1", "--format=%s%x00%P", commit)
        assert said == f"{sdlc.MOVE_SUBJECT}\\0{theirs}"
        names = rg._git(remote, "show", "--name-status", "--format=", commit).splitlines()''')
    p.write_text(t)
    EOF
    grep -n "gh()\|monkeypatch\b" tests/test_register_move.py | sed -n 1,80p | grep -n "R12" ; sed -n '/R12: through/,$p' tests/test_register_move.py | grep -n "gh\b\|gh()\|_prs\|_Fake\|__wrapped__"
Exit: 0
Output:
    1:# ---------------------------------------------------------------- R12: through a pull request
    5:    """A repo landing through pull requests, its register a file on `main` and on its remote,

### Call 64

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed or merged" 2>&1 | grep -E "^E  |passed|failed|Error" | head -10
Exit: 0
Output:
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'pr', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', 'ti...2026-12-01-4', 'kind': 'nit', 'title': 'Say how long a draft is kept', 'goes': 'Nits: docs', ..
    E       assert ('pr' == 'pr'
    E
    E           pr and 'pull request' in 'Move the register to GitHub issues: file 4 entries on o/r as issues, then commit "Move the register to GitHub issues" on main, setting [register] backend = "issues" and removing .sdlc/work/inbox.md? (ye
    tests/test_register_move.py:488: AssertionError
    E       KeyError: 'branch'
    tests/test_register_move.py:517: KeyError
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'pr', 'entries': [], 'already': [], ...}
    E       assert 1 == 0
    tests/test_register_move.py:102: AssertionError

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()

    def sub(old, new, count=1):
        global t
        assert t.count(old) == count, (old, t.count(old))
        t = t.replace(old, new)

    sub('''# `[git] land = "pr"` (554): a retrospective and a setup refresh, one path for both. The commit is''',
    '''# `[git] land = "pr"` (554): a retrospective, a setup refresh and a register move (589), one path
    # for all three. The commit is''')
    sub('''    """What the steps of a retrospective or a setup refresh through a pull request share, under the
        names of `_Close` that the readers of a base branch and its remote ask for: `of` is which of the
        two, never `kind`, which is a close's (`shipped` or `dropped`) wherever this file reads it. The
        command that hands it over sets what a new one is made of: `subject`, the `paths` changed in the
        checkout, `build`, giving the files only the commit holds (the report), and the `drafts` read
        into those, which go once the commit is kept."""''',
    '''    """What the steps of a retrospective, a setup refresh or a register move through a pull request
        share, under the names of `_Close` that the readers of a base branch and its remote ask for:
        `of` is which of them, never `kind`, which is a close's (`shipped` or `dropped`) wherever this
        file reads it. The command that hands it over sets what a new one is made of: `subject`, the
        `paths` changed in the checkout, `build`, giving the files only the commit holds (the report),
        and the `drafts` read into those, which go once the commit is kept.

        A register move (589) sets three more. `prepare()`, run once the remote's base is known and
        unless the record is to be finished, reads that base's register and sets `terms`, what its yes
        is given on, folded into the key and kept in the record; it gives the refusals. `before()`, run
        after the yes and before the commit is made or made again, brings GitHub in line with that
        register: why not, or None. `remade()` gives the files a commit made again on the newer base
        holds, built on that base's tree in place of git's three-way merge."""''')
    sub('''        # A retrospective's `Sdlc-Seeds:` line on a register on issues (590 R10), or None.
            self.seeds: str | None = None
    ''', '''        # A retrospective's `Sdlc-Seeds:` line on a register on issues (590 R10), or None.
            self.seeds: str | None = None
            self.terms: dict = {}
            self.prepare: Callable[[], list[str]] | None = None
            self.before: Callable[[], str | None] | None = None
            self.remade: Callable[[], dict[str, str | None]] | None = None
    ''')
    sub('''    r.report["state"] = r.stands
        r.key = _commands_key({"kind": r.of, "base": r.trunk, "remote": r.remote,
                               "subject": r.subject if r.fresh else entry["subject"]})  # fmt: skip''',
    '''    r.report["state"] = r.stands
        if r.prepare is not None:
            if r.stands in r.table["finishes"]:
                r.terms = dict(entry.get("terms") or {})
            elif refusals := r.prepare():
                return _refuse(r, *refusals)
        r.key = _commands_key({"kind": r.of, "base": r.trunk, "remote": r.remote,
                               "subject": r.subject if r.fresh else entry["subject"], **r.terms})  # fmt: skip''')
    sub('''def _unagreed(r: _RecordPr) -> int:''', '''def _approved(r: _RecordPr) -> dict:
        """What the record keeps of the yes this run carries: its key, and what it was given on."""
        return {"approved": r.key, **({"terms": r.terms} if r.terms else {})}


    def _unagreed(r: _RecordPr) -> int:''')
    sub('''    main = r.main
        if why := _other_retrospective(r, base):
            return "", why
        side, register = commit, {}''', '''    main = r.main
        if why := _other_retrospective(r, base):
            return "", why
        if r.remade is not None:
            tree, why = _tree_with(main, r.tip, r.remade())
            return ("", why) if why else _remade_on_tip(r, commit, tree)
        side, register = commit, {}''')
    sub('''    tree, why = _tree_with(main, tree, register)
        if why:
            return "", why
        if tree == sdlc._git(main, "rev-parse", f"{r.tip}^{{tree}}"):''', '''    tree, why = _tree_with(main, tree, register)
        if why:
            return "", why
        return _remade_on_tip(r, commit, tree)


    def _remade_on_tip(r: _RecordPr, commit: str, tree: str) -> tuple[str, str | None]:
        """(`tree` committed on the base branch's tip with `commit`'s message and author, why not), or
        why not when the tip holds all of it already."""
        main = r.main
        if tree == sdlc._git(main, "rev-parse", f"{r.tip}^{{tree}}"):''')
    sub('''    if not _record_agreed(r):
            return _unagreed(r)
        made, texts, why = _record_commit(r, head)''', '''    if not _record_agreed(r):
            return _unagreed(r)
        if r.before is not None and (why := r.before()):
            return _refuse(r, why)
        made, texts, why = _record_commit(r, head)''')
    sub('''        commit=commit, made=made, paths=r.paths, files=sorted({*r.paths, *texts}),
            drafts=r.drafts, cleared=False, approved=r.key, number=None, url=None, pushed=None,
            told=None, text=None, seen={},
        )  # fmt: skip''', '''        commit=commit, made=made, paths=r.paths, files=sorted({*r.paths, *texts}),
            drafts=r.drafts, cleared=False, number=None, url=None, pushed=None, told=None, text=None,
            seen={}, **_approved(r),
        )  # fmt: skip''')
    sub('''    if moved:
            commit, why = _remake_record(r, entry["commit"], entry["base"])''', '''    if moved and r.before is not None and (why := r.before()):
            return _refuse(r, why)
        if moved:
            commit, why = _remake_record(r, entry["commit"], entry["base"])''')
    sub('''    if err := _save_record(r, pushed=commit, approved=r.key):''', '''    if err := _save_record(r, pushed=commit, **_approved(r)):''')
    sub('''    if err := _save_record(r, approved=r.key):
            return _refuse(r, err)
        return _said_record(r)''', '''    if err := _save_record(r, **_approved(r)):
            return _refuse(r, err)
        return _said_record(r)''')
    sub('''    """The pull request's text, from the commit it proposes: how to merge it, then a retrospective's
        report or a setup's files, no closing keyword in either left live."""''', '''    """The pull request's text, from the commit it proposes: how to merge it, then a retrospective's
        report, a setup's files or what a register move does, no closing keyword in any left live."""''')
    sub('''        lost = "the next retrospective wouldn't start from it"
        else:''', '''        lost = "the next retrospective wouldn't start from it"
        elif r.of == "register":
            prose = (
                "It moves the register to GitHub issues, where every entry it held is already, each "
                "under its own id: it sets `[register] backend = \\"issues\\"` and removes the file.\\n\\n"
                "It changes:\\n\\n" + "".join(f"- `{p}`\\n" for p in entry["files"])
            )
            folder, lost = sdlc.HOST_DIR, "its subject no longer says the register moved"
        else:''')
    sub('''        if r.of == "retro"
            else "the next retrospective reads it as made by hand, not as setup's"
        )''', '''        if r.of == "retro"
            else "the register moved all the same, under another subject"
            if r.of == "register"
            else "the next retrospective reads it as made by hand, not as setup's"
        )''')
    p.write_text(t)
    EOF
    grep -n "^from collections.abc\|^import" scripts/closing.py | head
Exit: 0
Output:
    67:import difflib
    68:import hashlib
    69:import json
    70:import os
    71:import platform
    72:import re
    73:import secrets
    74:import shlex
    75:import subprocess
    76:import sys

### Call 66

Command:
    sed -n 76,90p scripts/closing.py
Exit: 0
Output:
    import sys
    import tempfile
    import threading
    from collections.abc import Callable, Iterator
    from contextlib import ExitStack, contextmanager, suppress
    from datetime import UTC, date, datetime, timedelta
    from datetime import time as dtime
    from functools import partial
    from pathlib import Path

    import frontmatter

    sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    old = '''RECORD_LIFECYCLES = {"retro": RETRO_RECORD_LIFECYCLE, "setup": SETUP_RECORD_LIFECYCLE}'''
    new = '''# A register moved to GitHub issues through a pull request (589): the same, `register` moving it.
    REGISTER_RECORD_LIFECYCLE = {
        "states": ("proposed", "stale", "merged", "closed"),
        "transitions": (
            (None, "proposed", "register"),
            ("proposed", "stale", "by hand"),
            ("stale", "proposed", "register"),
            ("proposed", "merged", "by hand"),
            ("stale", "merged", "by hand"),
            ("proposed", "closed", "by hand"),
            ("stale", "closed", "by hand"),
            ("closed", "proposed", "by hand"),
            ("merged", None, "register"),
            ("closed", None, "register"),
        ),
        "begins": (None, "closed"),
        "refreshes": ("stale",),
        "finishes": ("merged",),
    }
    RECORD_LIFECYCLES = {
        "retro": RETRO_RECORD_LIFECYCLE,
        "setup": SETUP_RECORD_LIFECYCLE,
        "register": REGISTER_RECORD_LIFECYCLE,
    }'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    t = t.replace('''    """The state of a retrospective or a setup refresh in flight, one of `RECORD_LIFECYCLES`', read''',
    '''    """The state of a retrospective, a setup refresh or a register move in flight, one of
        `RECORD_LIFECYCLES`', read''')
    p.write_text(t)

    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''# The retrospective and the setup refresh landing through a pull request (554), at most one of each,
    # under `retro` and `setup`, in the git common dir:''', '''# The retrospective, the setup refresh and the register move landing through a pull request (554,
    # 589), at most one of each, under `retro`, `setup` and `register`, in the git common dir:''')
    sub('''# `seen`, the tracker's last answer and when. Written by `retro-commit` and `setup-commit` alone,
    # under `_main_lock()`, and gone once merged; `status`, `readiness` and the nudge only read it.''',
    '''# `seen`, the tracker's last answer and when; and a move's `terms`, what its yes was given on.
    # Written by `retro-commit`, `setup-commit` and `register` alone, under `_main_lock()`, and gone
    # once merged; `status`, `readiness` and the nudge only read it.''')
    sub('''RECORD_STEPS = {"retro": "/sdlc:retro", "setup": "/sdlc:setup"}''',
    '''RECORD_STEPS = {"retro": "/sdlc:retro", "setup": "/sdlc:setup", "register": "/sdlc:setup register"}''')
    sub('''RECORD_BRANCH_RE = re.compile(r"sdlc-(?:retro-\\d{4}-\\d{2}-\\d{2}|setup)-[0-9a-f]{7}")''',
    '''RECORD_BRANCH_RE = re.compile(r"sdlc-(?:retro-\\d{4}-\\d{2}-\\d{2}|setup|register)-[0-9a-f]{7}")''')
    p.write_text(t)
    EOF
    grep -n "RECORD_BRANCH_RE = \|RECORD_STEPS = " scripts/sdlc.py
Exit: 0
Output:
    5758:RECORD_STEPS = {"retro": "/sdlc:retro", "setup": "/sdlc:setup", "register": "/sdlc:setup register"}
    5761:RECORD_BRANCH_RE = re.compile(r"sdlc-(?:retro-\d{4}-\d{2}-\d{2}|setup|register)-[0-9a-f]{7}")

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''        self.remade: Callable[[], dict[str, str | None]] | None = None
    ''', '''        self.remade: Callable[[], dict[str, str | None]] | None = None
            self.shown: Callable[[str, str], tuple[str, str]] | None = None
    ''')
    sub('''    register: why not, or None. `remade()` gives the files a commit made again on the newer base
        holds, built on that base's tree in place of git's three-way merge."""''', '''    register: why not, or None. `remade()` gives the files a commit made again on the newer base
        holds, built on that base's tree in place of git's three-way merge. `shown(question, preview)`
        gives the question and the preview `--check` asks in their place."""''')
    sub('''        report.update(question=_record_question(r), approves=r.key,
                          preview=sdlc._preview_cut("\\n".join(lines), None))  # fmt: skip''',
    '''        question, preview = _record_question(r), sdlc._preview_cut("\\n".join(lines), None)
            if r.shown is not None:
                question, preview = r.shown(question, preview)
            report.update(question=question, approves=r.key, preview=preview)''')
    p.write_text(t)

    p = Path("scripts/sdlc.py")
    t = p.read_text()
    old = '''    dirty = _git(home, "status", "--porcelain", "--untracked-files=no")
        here = {p for _, p in _status_entries(home)} & {reg, conf}
        if dirty or here:
            refusals.append(f"the main checkout ({home}) has uncommitted changes: commit them or set "
                            "them aside, and run it again")  # fmt: skip
        land = report["land"] = _base_land(home, cfg)
        if refusals:
            return emit(1)
        repo = _move_repo(home, cfg)
        with nullcontext() if check_only else closing._main_lock(home):'''
    new = '''    # What a proposal that stopped before putting the checkout back left is its own (R12).
        left = (record_proposals(home).get("register") or {}).get("cleared") is False
        status = [(xy, p) for xy, p in _status_entries(home) if not (left and p in (reg, conf))]
        if any(xy != "??" or p in (reg, conf) for xy, p in status):
            refusals.append(f"the main checkout ({home}) has uncommitted changes: commit them or set "
                            "them aside, and run it again")  # fmt: skip
        land = report["land"] = _base_land(home, cfg)
        if refusals:
            return emit(1)
        repo = _move_repo(home, cfg)
        r = None
        if land != LAND_MODES[0] or in_flight:
            r = _move_record(home, cfg, report, repo, check_only, approved)
            with nullcontext() if check_only else closing._main_lock(home):
                code = closing._record_pr(r, [], [])
            if code is not None:
                if code and not check_only and not left and r.entry is None or r.entry.get("cleared"):
                    _git(home, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *r.paths)
                _BASE_CONFIGS.clear()
                return code
            for key in ("done", "state", "pr", "skipped", "asks"):
                report.pop(key, None)
            report["land"] = land
        with nullcontext() if check_only else closing._main_lock(home):'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old = '''        code = _move_commit(home, report, made, [conf, *([reg] if tracked else [])])
        _BASE_CONFIGS.clear()
        return emit(code)
    '''
    new = '''        code = _move_commit(home, report, made, [conf, *([reg] if tracked else [])])
            if code == 0 and r is not None:
                closing._leave_record(r, report)
        _BASE_CONFIGS.clear()
        return emit(code)


    def _move_record(
        home: Path, cfg: dict, report: dict, repo: str, check_only: bool, approved: str | None
    ):
        """A register move through a pull request (R12), as `closing._record_pr()` takes it: a record
        of kind `register` whose `prepare()` reads the remote's base branch's register, whose
        `before()` brings GitHub in line with it (filing, updating, and retiring what the base branch
        has dropped since this move filed it, naming the commit that did) and, for a new one, writes
        the config's edit and the register's removal in the checkout, whose `remade()` builds a commit
        made again from that base's tree, and whose `shown()` words its question."""
        trunk = cfg["git"]["base"]
        reg, conf = f"{work_rel(home)}/{INBOX}", f"{HOST_DIR}/config.toml"
        r = closing._RecordPr(home, cfg, "register", report["land"], check_only, approved, report)
        r.subject = MOVE_SUBJECT
        tracked = _git(home, "cat-file", "-e", f"HEAD:{reg}") is not None
        r.paths = [conf, *([reg] if tracked else [])]
        report.update(done=[])
        held: dict = {}

        def prepare() -> list[str]:
            if not closing._held_here(home, r.tip):
                return [f"{r.remote}'s {trunk} is at {r.tip[:7]}, which this clone hasn't fetched, so "
                        f"its register can't be read: `git fetch {r.remote}`, then run it again"]  # fmt: skip
            text = register_file.read(home, r.tip)
            was = _shown_text(home, r.tip, conf) or ""
            made, why = _backend_edit(was)
            plan = _move_plan(home, text, retiring=True)
            report.update({k: plan[k] for k in ("entries", "already", "notes")})
            report["config"] = "".join(difflib.unified_diff(
                was.splitlines(keepends=True), (made or was).splitlines(keepends=True),
                f"a/{conf}", f"b/{conf}",
            ))  # fmt: skip
            held.update(plan=plan, made=made)
            found = plan["refusals"] + ([why] if why else [])
            if not found:
                r.terms = _move_terms(plan, made)
            return found

        def before() -> str | None:
            plan = held["plan"]
            reasons = {
                i: f"removed from {trunk}'s register in "
                + (_git(home, "log", "-1", "--format=%h", "-S", f"## [{i}]", r.tip, "--", reg) or "?")
                for i in plan["retire"]
            }
            if why := _move_file(home, plan, reasons):
                return (f"filing stopped: {why}. Nothing is proposed, and {trunk}'s {reg} is still the "
                        "register: run it again, which files nothing twice")  # fmt: skip
            if r.fresh:
                Path(home, conf).write_bytes(held["made"].encode("utf-8"))
                (home / reg).unlink(missing_ok=True)
            return None

        def shown(question: str, preview: str) -> tuple[str, str]:
            plan = held.get("plan")
            if plan is None:
                return question, preview
            count = _move_count(plan) + (f", retire {len(plan['retire'])}" if plan["retire"] else "")
            if r.fresh:
                clause = closing._record_clause(r).replace(
                    "commit them as", f"commit the config's edit and {reg}'s removal as", 1
                )
                question = f"{MOVE_SUBJECT}: {count} on {repo} as issues, then {clause}? (yes / no)"
                line = (f'Proposed: "{MOVE_SUBJECT}" on a branch of its own, into {trunk}, setting '
                        f'[register] backend = "issues" and removing {reg}')  # fmt: skip
            else:
                question = f"{MOVE_SUBJECT}: {count} on {repo} as {trunk}'s register now has them, " \\
                    f"then {question[0].lower()}{question[1:]}"
                line = f"Goes on with {r.entry.get('url') or r.entry['branch']}"
            return question, _move_preview(report, repo, line)

        r.prepare, r.before, r.shown = prepare, before, shown
        r.remade = lambda: {conf: held["made"], reg: None}
        return r
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed or merged" 2>&1 | grep -E "^E  |passed|failed|Error" | head -10
Exit: 0
Output:
    E               AttributeError: 'NoneType' object has no attribute 'get'
    scripts/sdlc.py:11842: AttributeError
    E               AttributeError: 'NoneType' object has no attribute 'get'
    scripts/sdlc.py:11842: AttributeError
    E               AttributeError: 'NoneType' object has no attribute 'get'
    scripts/sdlc.py:11842: AttributeError
    3 failed, 31 deselected in 2.01s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed or merged" 2>&1 | grep -E "^E  |passed|failed|Error" | head -12
Exit: 0
Output:
    E       AssertionError: assert '■ Register move: Move the register to GitHub issues' in '<tmp>/pytest-of-<user>/pytest-1005/test_a_move_is_proposed_on_i...n version that set this repo up
    E        +  where '<tmp>/pytest-of-<user>/pytest-1005/test_a_move_is_proposed_on_i...n version that set this repo up (now 2.2.0)  /sdlc:setup\n\n■ Problems: 0\n    none ✅\n\n■ Needs you:
    E        +    where <function _status at 0x10bc9f560> = rg._status
    <path-to-clone>/.claude/worktrees/589-register-moves-to-issues/tests/test_register_move.py:508: AssertionError
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'pr', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', 'ti...'id': '2026-12-01-2', 'kind': None, 'title': 'Saving a draft loses its title', 'goes': None, ..
    E       assert 1 == 0
    tests/test_register_move.py:102: AssertionError
    2 failed, 1 passed, 31 deselected in 4.95s

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    def sub(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    sub('''    a["retro_said"] = record_said(home, a["trunk"], "retro")
    ''', '''    a["retro_said"] = record_said(home, a["trunk"], "retro")
        a["register_said"] = record_said(home, a["trunk"], "register")
    ''')
    sub('''    elif due and due["due"]:
            print(f"\\n■ Retro due: {'; '.join(due['why'])}  /sdlc:retro")
    ''', '''    elif due and due["due"]:
            print(f"\\n■ Retro due: {'; '.join(due['why'])}  /sdlc:retro")
        if moving := a.get("register_said"):  # a register move in flight (589 R12)
            print(f"\\n■ Register move: {moving['line']}")
    ''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed_move_follows" 2>&1 | grep -E "refusals|passed|failed" | head; uv run --group dev python - <<'EOF' 2>&1 | tail -5
    EOF
Exit: 0
Output:
    1 failed, 33 deselected in 1.78s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed_move_follows" -vv 2>&1 | grep -oE "'refusals': \[[^]]*\]" | head -3
Exit: 0
Output:
    (Bash completed with no output)

### Call 72

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed_move_follows" 2>&1 | grep -E "^E |^>" | head -12
Exit: 0
Output:
    >       shown = _check(root, capsys)
    >       assert code == 0, out
    E       AssertionError: {'subject': 'Move the register to GitHub issues', 'land': 'pr', 'entries': [{'id': '2026-12-01-1', 'kind': 'idea', 'ti...'id': '2026-12-01-2', 'kind': None, 'title': 'Saving a draft loses its title', 'goes': None, ..
    E       assert 1 == 0

### Call 73

Command:
    cat > /tmp/589_probe.py <<'EOF'
    import json, sys
    sys.path.insert(0, "tests")
    import pytest
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_move.py")
    t = p.read_text()
    t = t.replace('''def _check(root: Path, capsys) -> dict:
        code, out = _move(root, capsys, check_only=True)
        assert code == 0, out
        return out''', '''def _check(root: Path, capsys) -> dict:
        code, out = _move(root, capsys, check_only=True)
        assert code == 0, out["refusals"]
        return out''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed_move_follows" 2>&1 | grep -E "^E " | head -6
Exit: 0
Output:
    E       AssertionError: ["Move the register to GitHub issues, https://github.com/o/r/pull/1003 is proposed and hasn't landed, and only one goe...re. Merge that one and run /sdlc:setup register again, or close it on GitHub, and what is here
    E       assert 1 == 0

### Call 74

Command:
    sed -n 8255,8290p scripts/retro.py | grep -n "paths\|_RecordPr" 
Exit: 0
Output:
    16:        r = sdlc.closing._RecordPr(home, cfg, "retro", land, check_only, approved, report)
    17:        r.subject, r.paths = report["commit"], [p for p in changed if p in allowed]
    31:            r.paths = sorted({*r.paths, *held})
    36:        report.update(refusals=[], paths=[*r.paths, report_at] if r.paths else [])

### Call 75

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed or merged" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert '■ Register move: Move the register to GitHub issues' in '<tmp>/pytest-of-<user>/pytest-1010/test_a_move_is_proposed_on_i...n version that set this repo up
    E        +  where '<tmp>/pytest-of-<user>/pytest-1010/test_a_move_is_proposed_on_i...n version that set this repo up (now 2.2.0)  /sdlc:setup\n\n■ Problems: 0\n    none ✅\n\n■ Needs you:
    E        +    where <function _status at 0x1078fb560> = rg._status
    1 failed, 2 passed, 31 deselected in 5.85s

### Call 76

Command:
    grep -n "register_said\|retro_said" scripts/sdlc.py; grep -n "Retro: " scripts/sdlc.py
Exit: 0
Output:
    16872:    if a.get("register_said"):
    16873:        print(f"\n■ Register: {a['register_said']}")
    16889:    if proposed := a.get("retro_said"):  # in place of due: it is taken, and waits to land (554)
    16893:    if moving := a.get("register_said"):  # a register move in flight (589 R12)
    17146:    a["retro_said"] = record_said(home, a["trunk"], "retro")
    17147:    a["register_said"] = record_said(home, a["trunk"], "register")
    17163:    a["register_said"] = (
    16890:        print(f"\n■ Retro: {proposed['line']}")

### Call 77

Command:
    sed -n 16866,16875p scripts/sdlc.py; sed -n 17158,17170p scripts/sdlc.py
Exit: 0
Output:
            print(f"\n■ Setup: {a['setup']}")
        if a.get("update"):
            print(f"\n■ Update: {a['update']}")
        if a.get("register_said"):
            print(f"\n■ Register: {a['register_said']}")
        if up := a.get("unpushed"):
            print(f"\n■ Unpushed: {unpushed_line(up)}  /sdlc:publish")
        a["update"] = updates.update_nudge(root)
        a["gate_queue"] = gate_queue(home)
        a["machine"] = machine_use(home, cfg["git"]["base"])
        a["instructions"], a["instruction_problems"] = instructions(home, a["trunk"], alive)
        # How old the copy of the register on GitHub issues is, when GitHub couldn't be read (558).
        a["register_said"] = (
            register_github.status_line(home) if register_of(home) is register_github else None
        )
        print_status(a)
        return 0


    @command(

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    t = p.read_text()
    for old, new in [
        ('''    a["register_said"] = record_said(home, a["trunk"], "register")\n''', '''    a["register_move"] = record_said(home, a["trunk"], "register")\n'''),
        ('''    if moving := a.get("register_said"):  # a register move in flight (589 R12)''', '''    if moving := a.get("register_move"):  # a register move in flight (589 R12)'''),
    ]:
        assert t.count(old) == 1
        t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_register_move.py 2>&1 | tail -2
Exit: 0
Output:
    ..................................                                       [100%]
    34 passed in 21.92s

### Call 79

Command:
    uv run --group dev pytest -q -n 1 tests/test_record_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_feature_map.py tests/test_push.py 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Output:
    _________________ test_each_override_is_passed_where_it_is_set _________________
        def test_each_override_is_passed_where_it_is_set() -> None:
            or another dict fails here. A name passed is either the function's parameter (a wrapper in
            where it is passed, so nothing empties or edits it between."""
            passed, loose = {}, []
                    key, rows = (path.name, fn.name), _passed(fn)
                    passed[key] = sorted((name, ast.unparse(env)) for name, env in rows)
    >       assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
    FAILED tests/test_record_lifecycle.py::test_no_reader_of_the_state_is_left_out
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[REGISTER_RECORD_LIFECYCLE]
    FAILED tests/test_modules.py::test_only_the_backend_opens_the_register_s_file
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[register_github]
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    7 failed, 305 passed in 74.84s (0:01:14)

### Call 80

Command:
    uv run --group dev pytest -q -n 1 tests/test_modules.py tests/test_record_lifecycle.py::test_no_reader_of_the_state_is_left_out 2>&1 | grep -E "^E  " | cut -c1-400 | head -30
Exit: 0
Output:
    E         Omitting 23 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {('closing.py', '_remade_on_tip'): ["{'GIT_AUTHOR_NAME': name, "
    E                                             "'GIT_AUTHOR_EMAIL': email, "
    E                                             "'GIT_AUTHOR_DATE': at}"]}
    E         Right contains 1 more item:...
    E
    E         ...Full output truncated (4 lines hidden), use '-vv' to show
    E       AssertionError: {('closing.py', '_push'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"), ('run', "sdlc.git_env({'GIT_TERMINAL_PROMPT': ...'), ('_git_said', 'env'), ('_git_said', 'env'), ('_git_said', 'env'), ('_holds', 'env'), ('_rea
    E       assert {('closing.py... 'env')], ...} == {('sdlc.py', ...over)')], ...}
    E
    E         Omitting 32 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {('closing.py', '_remade_on_tip'): [('_commit_tree', 'env')]}
    E         Right contains 1 more item:
    E         {('closing.py', '_remake_record'): [('_commit_tree', 'env')]}
    E         Use -v to get more diff
    E       AssertionError: closing._remade_on_tip reads the state: list it
    E         sdlc.cmd_register_move reads the state: list it
    E         closing._remake_record is listed and reads it no more

### Call 81

Command:
    grep -n "def test_only_the_backend_opens_the_register_s_file" -B40 tests/test_modules.py | grep -n "REGISTER_READERS\|^.*= {\|_register_at\|fix_trailers" | head; grep -n "def test_the_line_between_script_and_module_holds" -B5 -A30 tests/test_modules.py | head -50
Exit: 0
Output:
    1345-    called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
    1346-    should_move = []
    1347-    for name, node in _functions(script_tree).items():
    1348-        if name not in called_by_module or name in called_beside:
    1349-            continue
    1350-        rest = [n for n in script_tree.body if n is not node]
    1351-        if not any(name in _named(n) for n in rest):
    1352-            should_move.append(name)
    1353-    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"
    1354-
    1355-
    1356-@pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    1357-def test_the_modules_are_loaded_by_path(
    1358-    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    1359-) -> None:
    1360-    """R4: the script loads the module by its path, never by an import or a `sys.path` edit,
    1361-    which `uv run --script` and the tests would each resolve differently."""
    1362-    source = script.read_text(encoding="utf-8")
    1363-    tree = ast.parse(source)
    1364-    imported = {

### Call 82

Command:
    sed -n 735,800p tests/test_modules.py; grep -n "REGISTER_GITHUB_NAMES\|^REGISTER_GITHUB\b\|_record_clause\|\"_leave_record\"\|\"_record_pr\"" tests/test_modules.py | head
Exit: 0
Output:
        """553 R12: `register_file.py` alone reads or writes the current register's file; everything
        else in `scripts/` that names it is listed with its reason."""
        found = {
            (path.name, name)
            for path in sorted((ROOT / "scripts").rglob("*.py"))
            if path != REGISTER_FILE_PY
            for name in _names_the_register(path.read_text(encoding="utf-8"))
        }
        assert not found - set(NAMES_THE_REGISTER), (
            f"read and write the register through `register_of()`: {found - set(NAMES_THE_REGISTER)}"
        )
        assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
        planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
        assert _names_the_register(planted) == {"peek"}, "the control"

    97:    "_record_pr",
    98:    "_leave_record",
    158:REGISTER_GITHUB_NAMES = {
    526:        REGISTER_GITHUB_NAMES,
    608:        pytest.param(SDLC_PY, REGISTER_GITHUB_PY, REGISTER_GITHUB_NAMES, id="register_github"),

### Call 83

Command:
    sed -n 85,100p tests/test_modules.py; sed -n 155,200p tests/test_modules.py
Exit: 0
Output:
    def _beside(name: str) -> list[Path]:
        """The modules bound to `sdlc.py` but `name`."""
        return [path for other, path in SDLC_BOUND.items() if other != name]


    # R2's named entries, as 500 R3 left them: land, land --close, land-check and land-verdicts.
    LANDING_NAMES = {
        "cmd_land",
        "cmd_land_close",
        "cmd_land_check",
        "_train_moved",
        "cmd_land_verdicts",
        "land_verdict",
        # 185: the train's clearance of a change's acceptance checks, which `agent --task
        # land-checks` asks before it runs and hashes the file it files a judgement of.
        "checks_clearance",
        "checks_sha",
        # 529 R15: a check's own limit in the landing's words, which the approver's prompt gives too.

### Call 84

Command:
    sed -n 723,735p tests/test_modules.py; grep -n "^def _move_plan" -A62 scripts/sdlc.py | head -70
Exit: 0
Output:
    11686-            out["chunks"][ident] = chunk
    11687-        if read_notes(filed_notes(home, ident)):
    11688-            out["notes"].append(ident)
    11689-    for ident in sorted(set(seen["entries"]) - set(chunks), key=register_github._order):
    11690-        on = seen["entries"][ident]
    11691-        title = next(iter(parse_entries(on["text"])), {}).get("title")
    11692-        if retiring and f"move:{ident}" in held:
    11693-            out["retire"].append(ident)
    11694-            out["entries"].append({"id": ident, "kind": None, "title": title, "goes": None,
    11695-                                   "action": "retire"})  # fmt: skip
    11696-        else:
    11697-            out["already"].append({"id": ident, "title": title, "issue": on["issue"]})
    11698-    return out
    11699-
    11700-
    11701-def _move_terms(plan: dict, config: str) -> dict:
    11702-    """What a yes to a move is given on, for its key: each entry it moves and its text, and the
    11703-    config it commits; never which of them are filed yet, so a rerun keeps its key."""
    11704-    texts = sorted([i, plan["chunks"][i]] for i in (*plan["file"], *plan["update"]))
    11705-    named = json.dumps([texts, config], ensure_ascii=False).encode("utf-8")

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    s = Path("scripts/sdlc.py")
    t = s.read_text()
    start = t.index("def _reads_back(ident: str, chunk: str) -> str | None:")
    end = t.index("def _move_terms(plan: dict, config: str) -> dict:")
    t = t[:start] + '''def _move_plan(home: Path, text: str | None, retiring: bool = False) -> dict:
        """`register_github.move_plan()` of the register `text`, with the seeds whose design notes are
        kept locally under `notes` (R14): they stay local, and the preview says so."""
        out = register_github.move_plan(home, text, retiring)
        out["notes"] = [e["id"] for e in out["entries"]
                        if e["action"] != "retire" and read_notes(filed_notes(home, e["id"]))]  # fmt: skip
        return out


    ''' + t[end:]
    s.write_text(t)

    g = Path("scripts/register_github.py")
    t = g.read_text()
    anchor = "# ------------------------------------------------------------ a seed's issue, a change's (R12, R13)"
    assert t.count(anchor) == 1
    block = '''# ------------------------------------------------------------ a register moved here (589)


    def _reads_back(ident: str, chunk: str) -> str | None:
        """Why entry `ident`'s text wouldn't read back from its comment by `view()`'s rules (past
        `ENTRY_CAP` with its marker, a fence left open, a second entry), or None."""
        found = _entry_of({"number": 0}, {"id": 0, "body": entry_comment(ident, chunk),
                                          "association": "OWNER"})  # fmt: skip
        if isinstance(found, tuple) and len(found) == 2 and found[1] == chunk:
            return None
        said = found if isinstance(found, str) else found[2] if len(found) > 2 else "its text changes"
        said = said.replace(f"#0's comment 0 ({ident}) ", "").replace("#0's comment 0: ", "")
        return f"{ident} wouldn't read back from its issue comment ({said}): mend it in the register"


    def move_plan(home: Path, text: str | None, retiring: bool = False) -> dict:
        """What moving the file register `text` here does, GitHub read fresh (589): each entry in id
        order under `entries`, with its `kind`, `title`, where it `goes` (`own issue`, or `Nits:
        <theme>`) and its `action`: `file` (not here), `filed` (here word for word, a stopped run's),
        `update` (here with other text, filed by a move, its `move:<id>` key says) or `retire` (filed by
        a move and gone from `text` since, read only when `retiring`). Then `already`, the entries
        here that `text` lacks, left alone; `refusals`, GitHub unreadable, each id another filed with
        other text, and each entry that wouldn't read back; and what `write()`'s plan is made of:
        `file` (the `filed` ones too, which a landing's plan skips), `update`, `retire` and the
        `chunks` by id. Writes nothing but `REGISTER_CACHE`."""
        home = sdlc.main_root(home)
        out: dict = {"entries": [], "already": [], "refusals": [], "file": [], "update": [],
                     "retire": [], "chunks": {}}  # fmt: skip
        found = sorted(sdlc.parse_entries(text or ""), key=lambda e: _order(e["id"]))
        chunks = _chunks(text or "")
        try:
            seen = view(fresh(home), adopting(home))
        except OSError as e:
            out["refusals"].append(f"{e}: nothing is filed until it can be")
            return out
        held = sends(home)
        for e in found:
            ident, chunk = e["id"], chunks[e["id"]]
            on = seen["entries"].get(ident)
            if on is None:
                action = "file"
            elif on["text"] == chunk:
                action = "filed"
            elif f"move:{ident}" in held:
                action = "update"
            else:
                action = "clash"
                out["refusals"].append(
                    f"{ident} is on GitHub already, on #{on['issue']}, with other text than the "
                    "register's, and this move didn't file it: retire one of the two, or give the "
                    "register's a new id from `next-entry`, then run it again"
                )
            kind = sdlc.entry_kind(e)
            goes = f"Nits: {sdlc.entry_theme(e) or NO_THEME}" if kind == "nit" else "own issue"
            out["entries"].append({"id": ident, "kind": kind, "title": e["title"], "goes": goes,
                                   "action": action})  # fmt: skip
            if action in ("file", "update") and (why := _reads_back(ident, chunk)):
                out["refusals"].append(why)
            if action != "clash":
                out["update" if action == "update" else "file"].append(ident)
                out["chunks"][ident] = chunk
        for ident in sorted(set(seen["entries"]) - set(chunks), key=_order):
            on = seen["entries"][ident]
            title = next(iter(sdlc.parse_entries(on["text"])), {}).get("title")
            if retiring and f"move:{ident}" in held:
                out["retire"].append(ident)
                out["entries"].append({"id": ident, "kind": None, "title": title, "goes": None,
                                       "action": "retire"})  # fmt: skip
            else:
                out["already"].append({"id": ident, "title": title, "issue": on["issue"]})
        return out


    '''
    t = t.replace(anchor, block + anchor)
    # moving() goes beside move_plan, out of the record section
    m_start = t.index("def moving(home: Path, ids: list[str]) -> None:")
    m_end = t.index("def _edit_keys(edits: dict) -> dict[str, str]:")
    moving = t[m_start:m_end]
    t = t[:m_start] + t[m_end:]
    t = t.replace(block + anchor, block + moving + anchor)
    g.write_text(t)
    EOF
    grep -n "^def moving\|^def move_plan\|^def _reads_back\|^def _edit_keys" scripts/register_github.py
Exit: 0
Output:
    460:def _edit_keys(edits: dict) -> dict[str, str]:
    937:def _reads_back(ident: str, chunk: str) -> str | None:
    949:def move_plan(home: Path, text: str | None, retiring: bool = False) -> dict:
    1007:def moving(home: Path, ids: list[str]) -> None:

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (path, old)
            t = t.replace(old, new)
        p.write_text(t)

    edit("scripts/register_github.py", [
    ('''  it couldn't set, and `plan["renamed"]`, R9's. `undo` does nothing: a filed issue isn't unfiled.''',
    '''  it couldn't set, and `plan["renamed"]`, R9's; with `plan["keep_ids"]`, a register move's (589),
      it renames nothing and stops at such an id, naming both comments. `undo` does nothing: a filed
      issue isn't unfiled.'''),
    ('''Two more readers, the retrospective's alone (590), outside that contract, never cached:''',
    '''A register moved here from its file (589) asks two more: `move_plan(home, text, retiring)`, what
    filing the file's `text` would do, read fresh, each entry `file`, `filed` (there word for word),
    `update` or `retire`, and its refusals; and `moving(home, ids)`, which records each id as the
    move's own (`move:<id>` in `REGISTER_SENDS`) before it is sent, so its later edit on the base
    branch is an `update`, never a clash.

    Two more readers, the retrospective's alone (590), outside that contract, never cached:'''),
    ])
    edit("scripts/sdlc.py", [
    ('''        if not closing._held_here(home, r.tip):''',
    '''        if _git(home, "cat-file", "-e", f"{r.tip}^{{commit}}") is None:'''),
    ])
    edit("tests/test_modules.py", [
    ('''    "_RecordPr",
        "_record_pr",
        "_leave_record",''', '''    "_RecordPr",
        "_record_pr",
        "_leave_record",
        # 589: a register move's question, in a record's words.
        "_record_clause",'''),
    ('''    "FILED_MARK",
    }  # fmt: skip''', '''    "FILED_MARK", "move_plan", "moving",
    }  # fmt: skip'''),
    ('''LEAVES_OUT = "leaves the path out of what it counts"
    NAMES_THE_REGISTER = {''', '''LEAVES_OUT = "leaves the path out of what it counts"
    MOVES_IT = "reads the base branch's file to move it to issues, and its one commit removes it (589)"
    NAMES_THE_REGISTER = {'''),
    ('''    ("sdlc.py", "cmd_ship_question"): NAMES_IT,''', '''    ("sdlc.py", "cmd_ship_question"): NAMES_IT,
        ("sdlc.py", "cmd_register_move"): MOVES_IT,
        ("sdlc.py", "_move_record"): MOVES_IT,'''),
    ])
    edit("tests/test_record_lifecycle.py", [
    ('''    "closing._remake_record": (_nothing_left, OPEN),''', '''    "closing._remade_on_tip": (_nothing_left, OPEN),'''),
    ('''    "sdlc.cmd_setup_commit": "goes the pull request's way while one is in flight, whatever its key",''',
    '''    "sdlc.cmd_setup_commit": "goes the pull request's way while one is in flight, whatever its key",
        "sdlc.cmd_register_move": "as `cmd_setup_commit()`, and reads whether one left the checkout",'''),
    ])
    EOF
    grep -n "_remake_record" tests/test_modules.py
Exit: 0
Output:
    1822:    ("closing.py", "_remake_record"): [
    1946:    ("closing.py", "_remake_record"): [("_commit_tree", "env")],

### Call 87

Command:
    sed -n 1818,1828p tests/test_modules.py
Exit: 0
Output:
        ("closing.py", "_release_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
        # 554: a retrospective's or setup's, each tree off any index too, made again as its author's.
        ("closing.py", "_record_commit"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
        ("closing.py", "_tree_with"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
        ("closing.py", "_remake_record"): [
            "{'GIT_AUTHOR_NAME': name, 'GIT_AUTHOR_EMAIL': email, 'GIT_AUTHOR_DATE': at}"
        ],
        ("updates.py", "latest_release"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        # 537: a pull request's files on an index of their own, and the tracker's fetch of it.
        ("pull_review.py", "_write_tree"): [
            "{'GIT_INDEX_FILE': str(work / 'index'), 'GIT_LFS_SKIP_SMUDGE': '1'}"

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); t = p.read_text()
    for old, new in [
        ('''    ("closing.py", "_remake_record"): [
            "{'GIT_AUTHOR_NAME': name''', '''    ("closing.py", "_remade_on_tip"): [
            "{'GIT_AUTHOR_NAME': name'''),
        ('''    ("closing.py", "_remake_record"): [("_commit_tree", "env")],''', '''    ("closing.py", "_remade_on_tip"): [("_commit_tree", "env")],'''),
    ]:
        assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_record_lifecycle.py tests/test_modules.py tests/test_register_move.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | cut -c1-300 | head -20
Exit: 0
Output:
    275 passed in 170.01s (0:02:50)

### Call 89

Command:
    uv run --group dev pytest -q "tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[REGISTER_RECORD_LIFECYCLE]" 2>&1 | grep -A20 "then:" | head -24; grep -n "### A setup refresh's pull request" -A30 docs/PROCESS.md | head -34
Exit: 75
Output:
    589-register-moves-to-issues: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 90

Command:
    grep -n "### A setup refresh's pull request" -A30 docs/PROCESS.md | head -34
Exit: 0
Output:
    341-`setup-commit` in `retro-commit`'s place. It is `proposed` while it waits, `stale` once the base
    342-branch moved or a run stopped, and `merged` or `closed` when GitHub says so.
    343-
    344-```mermaid
    345-stateDiagram-v2
    346-    proposed
    347-    stale
    348-    merged
    349-    closed
    350-    [*] --> proposed: setup-commit
    351-    stale --> proposed: setup-commit
    352-    proposed --> stale: by hand
    353-    proposed --> merged: by hand
    354-    stale --> merged: by hand
    355-    proposed --> closed: by hand
    356-    stale --> closed: by hand
    357-    closed --> proposed: by hand
    358-    merged --> [*]: setup-commit
    359-    closed --> [*]: setup-commit
    360-```

### Call 91

Command:
    grep -n "setup-commit" docs/PROCESS.md | head; sed -n 15,30p docs/PROCESS.md
Exit: 0
Output:
    351:    stale --> proposed: setup-commit
    358:    merged --> [*]: setup-commit
    359:    closed --> [*]: setup-commit
    365:other two, with `register` in `setup-commit`'s place. It is `proposed` while it waits, `stale` once
    of building, by hand or by the factory, ends at the same ship and close. `/sdlc:status` and
    `/sdlc:dashboard` read every open change at any point and write nothing.

    ```mermaid
    flowchart TD
      update["/sdlc:update, when a session says a release is out<br/>calls: config, update<br/>runs: claude plugin update, per install"] --> wupdate["WAIT: /sdlc:update"]
      wupdate -->|restart Claude Code| setup
      setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the r
      setup --> wsetup["WAIT: /sdlc:setup"]
      uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
      seeds["inbox.md: seeds"] --> intent
      seeds -.->|before its spec| fspike["/sdlc-factory:spike, in a session of its own<br/>calls: config, spike<br/>tries it in a throwaway checkout of the base branch"]
      fspike --> wfspike["WAIT: /sdlc-factory:spike"]
      wfspike -.->|a From a spike section in the seed's notes; its cost, Sdlc-Spike seed keys at close| fbuild
      intent["/sdlc:intent<br/>calls: config, status, entries, next, lookup, groups, nits, new, take-notes, sync"]
      intent --> wintent["WAIT: /sdlc:intent"]

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/PROCESS.md"); t = p.read_text()
    old = '''calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the register"]'''
    new = '''calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the register; with register, moves the register to GitHub issues"]'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_lifecycles.py tests/test_feature_map.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | cut -c1-300 | head
Exit: 0
Output:
    50 passed in 3.22s

### Call 93

Command:
    uv run --group dev pytest -q tests/test_record_lifecycle.py::test_a_register_move_goes_the_way_setup_does 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 47.02s

### Call 94

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "proposed" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -6
Exit: 0
Output:
    E       AssertionError: assert [] == ['2026-12-01-...2026-12-01-4']
    E
    E         Right contains 4 more items, first extra item: '2026-12-01-1'
    E         Use -v to get more diff
    E       AssertionError: assert {'2026-12-01-...03-1': 'file'} == {'2026-12-01-... 'filed', ...}
    E

### Call 95

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "follows" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -6
Exit: 0
Output:
    E       AssertionError: assert ['M\t.sdlc/config.toml'] == ['D\t.sdlc/wo.../config.toml']
    E
    E         At index 0 diff: 'M\t.sdlc/config.toml' != 'D\t.sdlc/work/inbox.md'
    E         Right contains one more item: 'M\t.sdlc/config.toml'
    E         Use -v to get more diff
    1 failed, 33 deselected in 2.68s

### Call 96

Command:
    grep -n "_BASE_CONFIGS.clear()" scripts/sdlc.py
Exit: 0
Output:
    11783:            _BASE_CONFIGS.clear()
    11828:    _BASE_CONFIGS.clear()

### Call 97

Command:
    sed -n 11776,11786p scripts/sdlc.py
Exit: 0
Output:
            r = _move_record(home, cfg, report, repo, check_only, approved)
            with nullcontext() if check_only else closing._main_lock(home):
                code = closing._record_pr(r, [], [])
            if code is not None:
                if code and not check_only and (r.entry or {}).get("cleared") is not False:
                    # What `before()` wrote and no commit kept goes back as `HEAD` has it.
                    _git(home, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *r.paths)
                _BASE_CONFIGS.clear()
                return code
            for key in ("done", "state", "pr", "skipped", "asks"):
                report.pop(key, None)

### Call 98

Command:
    uv run --group dev pytest -q tests/test_register_move.py -k "merged" 2>&1 | grep -E "^E  |passed|failed" | cut -c1-200 | head -4
Exit: 0
Output:
    E       AssertionError: assert <module 'sdlc_register_file' from '<path-to-clone>/.claude/worktrees/589-register-moves-to-issues/scripts/register_file.py'> is <module 'sdlc_reg
    E        +  where <module 'sdlc_register_file' from '<path-to-clone>/.claude/worktrees/589-register-moves-to-issues/scripts/register_file.py'> = <function register_of at 0x10a3
    E        +    where <function register_of at 0x10a3be660> = sdlc.register_of
    E        +  and   <module 'sdlc_register_github' from '<path-to-clone>/.claude/worktrees/589-register-moves-to-issues/scripts/register_github.py'> = sdlc.register_github

### Call 99

Command:
    uv run --group dev pytest -q tests/test_register_move.py 2>&1 | tail -1; uv run --group dev ruff check scripts tests 2>&1 | tail -15; uv run --group dev ruff format --check scripts tests 2>&1 | tail -5
Exit: 0
Output:
    11825 |         code = _move_commit(home, report, made, [conf, *([reg] if tracked else [])])
          |

    E501 Line too long (106 > 100)
         --> scripts/sdlc.py:11855:101
          |
    11853 |         if _git(home, "cat-file", "-e", f"{r.tip}^{{commit}}") is None:
    11854 |             return [f"{r.remote}'s {trunk} is at {r.tip[:7]}, which this clone hasn't fetched, so "
    11855 |                     f"its register can't be read: `git fetch {r.remote}`, then run it again"]  # fmt: skip
          |                                                                                                     ^^^^^^
    11856 |         text = register_file.read(home, r.tip)
    11857 |         was = _shown_text(home, r.tip, conf) or ""
          |

    Found 5 errors.
    11902 +             )
    11903 |             line = f"Goes on with {r.entry.get('url') or r.entry['branch']}"
          |

    2 files would be reformatted, 226 files already formatted

### Call 100

Command:
    uv run --group dev ruff format scripts tests 2>&1 | tail -2; uv run --group dev ruff check scripts tests --output-format concise 2>&1 | tail -10
Exit: 0
Output:
    2 files reformatted, 226 files left unchanged
    scripts/closing.py:4633:101: E501 Line too long (106 > 100)
    scripts/sdlc.py:5744:101: E501 Line too long (138 > 100)
    scripts/sdlc.py:11635:101: E501 Line too long (103 > 100)
    scripts/sdlc.py:11823:101: E501 Line too long (103 > 100)
    scripts/sdlc.py:11855:101: E501 Line too long (106 > 100)
    Found 5 errors.
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/closing.py. Call Read before editing.]

### Call 101

Command:
    for n in 5742 5743 5744 5745; do sed -n "${n}p" scripts/sdlc.py; done; sed -n 11633,11636p scripts/sdlc.py; sed -n 11821,11824p scripts/sdlc.py; sed -n 11853,11856p scripts/sdlc.py; sed -n 4631,4634p scripts/closing.py
Exit: 0
Output:
    # The retrospective, the setup refresh and the register move landing through a pull request (554,
    # 589), at most one of each, under `retro`, `setup` and `register`, in the git common dir: `branch`, its own on the remote, and `subject`;
    # `made`, the commit first made of the checkout's files, and `cleared`, whether those were put back;
        out = register_github.move_plan(home, text, retiring)
        out["notes"] = [e["id"] for e in out["entries"]
                        if e["action"] != "retire" and read_notes(filed_notes(home, e["id"]))]  # fmt: skip
        return out
            if why := _move_file(home, plan):
                refusals.append(f"filing stopped: {why}. Nothing is committed, and {trunk}'s {reg} is "
                                "still the register: run it again, which files nothing twice")  # fmt: skip
                return emit(1)
            if _git(home, "cat-file", "-e", f"{r.tip}^{{commit}}") is None:
                return [f"{r.remote}'s {trunk} is at {r.tip[:7]}, which this clone hasn't fetched, so "
                        f"its register can't be read: `git fetch {r.remote}`, then run it again"]  # fmt: skip
            text = register_file.read(home, r.tip)
                return _refuse(r, *refusals)
        r.key = _commands_key({"kind": r.of, "base": r.trunk, "remote": r.remote,
                               "subject": r.subject if r.fresh else entry["subject"], **r.terms})  # fmt: skip
        if r.stands in r.table["finishes"]:

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p = Path(path); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (path, old)
            t = t.replace(old, new)
        p.write_text(t)
    edit("scripts/sdlc.py", [
    ('''# The retrospective, the setup refresh and the register move landing through a pull request (554,
    # 589), at most one of each, under `retro`, `setup` and `register`, in the git common dir: `branch`, its own on the remote, and `subject`;
    ''', '''# The retrospective, the setup refresh and the register move landing through a pull request (554,
    # 589), at most one of each, under `retro`, `setup` and `register`, in the git common dir:
    # `branch`, its own on the remote, and `subject`;
    '''),
    ('''    out["notes"] = [e["id"] for e in out["entries"]
                        if e["action"] != "retire" and read_notes(filed_notes(home, e["id"]))]  # fmt: skip''',
    '''    kept = [e["id"] for e in out["entries"] if e["action"] != "retire"]
        out["notes"] = [i for i in kept if read_notes(filed_notes(home, i))]'''),
    ('''            refusals.append(f"filing stopped: {why}. Nothing is committed, and {trunk}'s {reg} is "
                                "still the register: run it again, which files nothing twice")  # fmt: skip''',
    '''            refusals.append(
                    f"filing stopped: {why}. Nothing is committed, and {trunk}'s {reg} is still the "
                    "register: run it again, which files nothing twice"
                )'''),
    ('''            return [f"{r.remote}'s {trunk} is at {r.tip[:7]}, which this clone hasn't fetched, so "
                        f"its register can't be read: `git fetch {r.remote}`, then run it again"]  # fmt: skip''',
    '''            return [
                    f"{r.remote}'s {trunk} is at {r.tip[:7]}, which this clone hasn't fetched, so its "
                    f"register can't be read: `git fetch {r.remote}`, then run it again"
                ]'''),
    ])
    edit("scripts/closing.py", [
    ('''    r.key = _commands_key({"kind": r.of, "base": r.trunk, "remote": r.remote,
                               "subject": r.subject if r.fresh else entry["subject"], **r.terms})  # fmt: skip''',
    '''    subject = r.subject if r.fresh else entry["subject"]
        r.key = _commands_key({"kind": r.of, "base": r.trunk, "remote": r.remote, "subject": subject,
                               **r.terms})  # fmt: skip'''),
    ])
    EOF
    sed -n 5740,5750p scripts/sdlc.py; uv run --group dev ruff format scripts tests 2>&1 | tail -1; uv run --group dev ruff check scripts tests --output-format concise 2>&1 | tail -3
Exit: 0
Output:
                "url": entry.get("url")}  # fmt: skip


    # The retrospective, the setup refresh and the register move landing through a pull request (554,
    # 589), at most one of each, under `retro`, `setup` and `register`, in the git common dir:
    # `branch`, its own on the remote, and `subject`;
    # `made`, the commit first made of the checkout's files, and `cleared`, whether those were put back;
    # `commit` and `base`, the commit now, and the base branch's it sits on; `pushed`, the sha last
    # pushed to `branch`; `told`, the commit the pull request was last told of, and `text`, a hash of
    # what it says; `number` and `url`, the pull request; `approved`, the key of what the yes covered;
    # `seen`, the tracker's last answer and when; and a move's `terms`, what its yes was given on.
    228 files left unchanged
    All checks passed!
    [This command modified 2 files you've previously read: scripts/closing.py, scripts/sdlc.py. Call Read before editing.]

### Call 103

Command:
    cat skills/setup/tune.md | head -40; grep -n "side file\|side_file" tests/test_skills.py | head -20
Exit: 0
Output:
    40:def _side_files(skill: Path) -> list[Path]:
    48:    return "\n".join(p.read_text(encoding="utf-8") for p in [skill, *_side_files(skill)])
    58:    """The land skill as a run reads it (508), its body with each side file spliced back where its
    552:    # A key read only in a step a side file holds is read all the same.
    793:    """554 R25: retro and setup each name a `pull-request.md` side file holding this way's steps,
    1356:    """553 R17: no sentence of the four, side files included, has the model edit, write or read
    1422:    """570 R6: the grilling's side file names no write, no dialog and nothing that files: what it
    1640:def test_tune_s_side_file_stays_short() -> None:
    1748:        # Untracked too: a new side file is named in its change before ship commits it.
    1760:def test_a_skill_s_side_files_are_named_by_it_and_hold_no_gate(skill: Path) -> None:
    1762:    never read, and one it names must exist. A side file only adds to a step: the skill's gate,
    1765:    side = {p.name for p in _side_files(skill)}
    1771:    # A bare pointer left naming a side file that was renamed names nothing the repo holds
    1775:    for path in _side_files(skill):
    1788:        p.name for p in _side_files(ship)
    1811:    supervisor runs them many times a session, so what only some runs need goes in a side file
    1826:    summary, and the build skill with the side files its run needs, so neither regrows unseen. At
    1832:    size = sum(p.stat().st_size for p in [skill, *_side_files(skill)])
    1837:# the condition in `SKILL.md` that reads each side file. A cut that needs one of these changed asks
    1875:        # the conditions that read the side files

### Call 104

Command:
    sed -n 1760,1790p tests/test_skills.py; sed -n 1820,1900p tests/test_skills.py | grep -n "setup\|SIZE\|BUDGET" | head
Exit: 0
Output:
        for path in _side_files(skill):
            body = path.read_text(encoding="utf-8")
            assert not body.startswith("---"), f"{path.name} has frontmatter"
            assert not re.search(r"^#+ .*WAIT", body, re.M), f"{path.name} holds a gate"
            for cmd in _block_commands(body):
                assert not cmd.startswith("git commit") and "sdlc.py ship" not in cmd, path.name


    def test_ship_branches_are_the_files_beside_ship() -> None:
        """`preflight` names each of ship's branch files from the script's table: a file the table
        lacks is never read, and an entry with no file is a read that fails."""
        ship = BY_ID["sdlc:ship"]
        assert list(sdlc.SHIP_BRANCHES) and set(sdlc.SHIP_BRANCHES) == {
            p.name for p in _side_files(ship)
        }
        text = ship.read_text(encoding="utf-8")
    1:ORIENTING_BUDGET = 6_000
    2:BUILD_SKILL_BUDGET = 62_500
    11:    assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
    14:    assert size <= BUILD_SKILL_BUDGET, f"the build skill's files are {size} bytes"

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/SKILL.md"); t = p.read_text()
    pairs = [
    ('''with `tune` to propose settings, and seeds for the code they need, from what the repo's own history shows, or with `reset` to put a doc or template override back to the plugin's default.''',
    '''with `tune` to propose settings, and seeds for the code they need, from what the repo's own history shows, with `register` to move the register from its file to GitHub issues, every entry kept under its own id, or with `reset` to put a doc or template override back to the plugin's default.'''),
    ('''argument-hint: "[product | project — add that doc | tune — fit the settings to the history | reset <doc | template | all>]"''',
    '''argument-hint: "[product | project — add that doc | tune — fit the settings to the history | register — move the register to GitHub issues | reset <doc | template | all>]"'''),
    ('''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
    ''', '''  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register *)'
    '''),
    ('''**Otherwise** (not `complete`, or the argument `product`, `project` or `reset`), `Read`''',
    '''**With the argument `register`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/register.md`
    instead of the drafts: it moves the register to GitHub issues, and Step 4 asks its question.

    **Otherwise** (not `complete`, or the argument `product`, `project` or `reset`), `Read`'''),
    ('''**Write nothing until the human says yes.**''',
    '''**With `register`**, the question is `register --to github --check`'s `question`, word for word,
    `(yes / no)` its answers, and the yes option's `preview` its `preview`; with `refusals` there is no
    question. After a yes, run `register.md`'s *After the yes*; a no moves nothing.

    **Write nothing until the human says yes.**'''),
    ]
    for old, new in pairs:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | cut -c1-300 | head -12
Exit: 0
Output:
    E       AssertionError: assert {'_move_recor...setup_commit'} == {'_retro_comm...setup_commit'}
    E
    E         Extra items in the left set:
    E         '_move_record'
    E         'cmd_register_move'
    E         Use -v to get more diff
    E       AssertionError: setup's SKILL.md is 158 lines
    E       assert 158 <= 150
    FAILED tests/test_skills.py::test_only_the_named_steps_push - AssertionError:...
    FAILED tests/test_skills.py::test_setup_s_skill_stays_under_its_budget - Asse...
    2 failed, 659 passed in 12.72s

### Call 106

Command:
    grep -n "def test_only_the_named_steps_push" -A60 tests/test_skills.py | grep -n "_retro_commit\|cmd_setup_commit\|_RecordPr\|_record_pr\|record" | head; grep -n "def test_setup_s_skill_stays_under_its_budget" -A12 tests/test_skills.py
Exit: 0
Output:
    27:974-    assert _callers_of(sources, "_push_record") == {"_propose_record", "_refresh_record"}
    28:975-    assert _callers_of(sources, "_drop_record_branch") == {"_propose_record", "_finish_record"}
    29:976-    assert _callers_of(sources, "_record_pr") == {"_retro_commit", "cmd_setup_commit"}
    1634:def test_setup_s_skill_stays_under_its_budget() -> None:
    1635-    """A rerun on a set-up repo reads `SKILL.md` alone: what only drafting needs is in drafts.md."""
    1636-    lines = len(BY_ID["sdlc:setup"].read_text(encoding="utf-8").splitlines())
    1637-    assert lines <= 150, f"setup's SKILL.md is {lines} lines"
    1638-
    1639-
    1640-def test_tune_s_side_file_stays_short() -> None:
    1641-    """561 R12: `tune.md` holds the goal, the outlets and the order of the writes: the figures are
    1642-    the script's, so prose saying what to read has nothing to add."""
    1643-    lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()
    1644-    assert len(lines) <= 70, f"setup's tune.md is {len(lines)} lines"
    1645-
    1646-

### Call 107

Command:
    grep -n "def _callers_of" -A14 tests/test_skills.py; sed -n 960,980p tests/test_skills.py
Exit: 0
Output:
        assert "sdlc.py publish" in publish.content
        # The core's code, retro's and closing's halves included, so a push added there counts as
        # one outside.
        sources = _core_sources()
        assert _push_faults(sources) == []
        assert _callers_of(sources, "_push_change") == LEASED_CALLERS
        assert _callers_of(sources, "_propose") == {"_close_pr"}
        assert _callers_of(sources, "_close_pr") == {"cmd_close"}
        assert _callers_of(sources, "_propose_release") == {"_release_pr"}
        assert _callers_of(sources, "_release_pr") == {"cmd_release"}
        drops = _callers_of(sources, "_drop_release_branch")
        assert drops == {"_finish_release", "_leave_proposal"}, drops
        assert _callers_of(sources, "_leave_proposal") == {"cmd_release"}
        assert _callers_of(sources, "_push_record") == {"_propose_record", "_refresh_record"}
        assert _callers_of(sources, "_drop_record_branch") == {"_propose_record", "_finish_record"}
        assert _callers_of(sources, "_record_pr") == {"_retro_commit", "cmd_setup_commit"}

        # Close pushes in its own `push` step (172), which only its run of the steps calls, once
        # `_close_preview()` has read `git.push` through `_push_plan()`. Release pushes the tags of one
        # its pull request landed in `_push_tags()`, which only the finish calls.

### Call 108

Command:
    grep -n "^def _function" -A10 tests/test_skills.py
Exit: 0
Output:
    862:def _function(source: str, name: str) -> str:
    863-    return source.split(f"\ndef {name}(")[1].split("\ndef ")[0]
    864-
    865-
    866-CORE_SOURCES = ("sdlc.py", "retro.py", "closing.py")
    867-# A git call naming push: `_git(home, "push", …)`, `_git_err(…)`, or a `["git", …]` list.
    868-GIT_PUSH = re.compile(r'_git\w*\(\s*\w+,\s*"push"|\["git",[^\]]*"push"')
    869-
    870-
    871-def _core_sources() -> list[str]:
    872-    """Each core file's text, apart: `_function()` reads a body up to the next `def`, which

### Call 109

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/SKILL.md"); t = p.read_text()
    pairs = [
    ('''**With the argument `tune`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md`
    instead of the drafts, or, with no `.sdlc/config.toml`, say to run `/sdlc:setup` first and stop.

    **With the argument `register`**, complete or not, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/register.md`
    instead of the drafts: it moves the register to GitHub issues, and Step 4 asks its question.
    ''', '''**With the argument `tune` or `register`**, complete or not, `Read` its side file in place of the
    drafts, `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md` or `register.md` beside it (which says what
    Step 4 asks), or, with no `.sdlc/config.toml`, say to run `/sdlc:setup` first and stop.
    '''),
    ('''**With `register`**, the question is `register --to github --check`'s `question`, word for word,
    `(yes / no)` its answers, and the yes option's `preview` its `preview`; with `refusals` there is no
    question. After a yes, run `register.md`'s *After the yes*; a no moves nothing.

    **Write nothing until the human says yes.**''', '''**Write nothing until the human says yes.**'''),
    ]
    for old, new in pairs:
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    p.write_text(t)
    print(len(t.splitlines()))
    p = Path("skills/setup/register.md"); t = p.read_text()
    old = '''With `question` null, a yes already given covers the next step of a move in flight (`state`): run
    it below with no `--approved`. Otherwise Step 4 asks the `question`, word for word, with the
    `preview` on its yes option.'''
    new = '''With `question` null, a yes already given covers the next step of a move in flight (`state`): run
    it below with no `--approved`. Otherwise Step 4 is this question, in place of the one it words:
    `question`, word for word, `(yes / no)` its answers, and `preview` the yes option's `preview`. Only a
    yes moves anything; a no moves nothing.'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    p = Path("scripts/sdlc.py"); t = p.read_text()
    old = '''    """A register move through a pull request (R12), as `closing._record_pr()` takes it: a record'''
    new = '''    """A register move through a pull request (R12), as `closing`'s record steps take it: a record'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    p = Path("tests/test_skills.py"); t = p.read_text()
    old = '''    assert _callers_of(sources, "_record_pr") == {"_retro_commit", "cmd_setup_commit"}'''
    new = '''    assert _callers_of(sources, "_record_pr") == {
            "_retro_commit", "cmd_setup_commit", "cmd_register_move",
        }  # fmt: skip'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | cut -c1-300 | head -12
Exit: 0
Output:
    152
    E       AssertionError: setup's SKILL.md is 152 lines
    E       assert 152 <= 150
    FAILED tests/test_skills.py::test_setup_s_skill_stays_under_its_budget - Asse...
    1 failed, 660 passed in 14.40s

### Call 110

Command:
    awk 'NR>28 {print NR": "length($0)": "$0}' skills/setup/SKILL.md | awk -F': ' '$2>0 && $2<60' | head -40
Exit: 0
Output:
    38: 7: ```bash
    39: 42: cd "$(git rev-parse --show-toplevel)" && \
    44: 3: ```
    52: 43: plugin changed under the docs setup copied.
    71: 40: ## Step 4 — WAIT for explicit approval
    75: 7: ```bash
    77: 3: ```
    99: 32: ## Step 5 — Write and prove it
    105: 59: `.sdlc/templates/`, and refuses one with uncommitted edits:
    107: 7: ```bash
    109: 3: ```
    114: 48: commit: leave `setup-commit` out), and prove it:
    116: 7: ```bash
    121: 3: ```
    125: 59: it passed; a gate that fails on a clean tree isn't one yet.
    127: 29: ## Step 6 — Report and stop
    139: 3: ```
    142: 3: ```
    144: 56: Then the next step: `/sdlc:intent` for the first change.
    146: 15: ## Out of scope

### Call 111

Command:
    sed -n 45,70p skills/setup/SKILL.md; sed -n 110,126p skills/setup/SKILL.md
Exit: 0
Output:
    **Otherwise** (not `complete`, or the argument `product`, `project` or `reset`), `Read`
    `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now. `drafts.md` holds what `drift`'s lists mean,
    what each argument drafts, and Steps 1 to 3, which draft every file. Then come back for Step 4.


    Then record what setup offered, so the next `drift` compares against it (`--created`: each file
    this run created, none on a refresh; `--gitignore-line` when it added the `.claude/worktrees/` line). Then commit what was
    written, `.sdlc/setup.json` added for you, unless Step 4's `--check` refused (that yes approved no
    commit: leave `setup-commit` out), and prove it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py record --created <paths created> && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit <paths written>; \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet
    ```

    Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
    which isn't, rather than reporting success. If a gate command was set, run it once and say whether
    it passed; a gate that fails on a clean tree isn't one yet.

### Call 112

Command:
    sed -n 71,98p skills/setup/SKILL.md | awk '{print length($0)": "$0}'
Exit: 0
Output:
    95: It writes nothing. `<commit>` is `commit them as "<subject>"`, or, with `refusals`, `leave them
    94: uncommitted (<refusal>)`, the first; with `land` `pr`, the JSON's `commits`, word for word, as
    92: `pull-request.md` says, with Steps 5 and 6. Add each `dirty` path's diff to the yes options'
    96: `preview`, labelled as uncommitted edits already there, which the commit carries too. With seeds
    98: (`tune`), add `and file <ids> as "File <ids>"` to `<commit>`, and the register to the paths, never
    98: the script's; with no config edit, skip the script, use that clause alone. Ask, every path listed:
    0:
    91: > `Write these files and edits, then <commit>: <paths>? (yes / change one / leave one out)`
    0:
    99: Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    95: an option in that order, labelled as written, `header` the skill's name, and each path with its
    97: edit's diff, and each seed exactly as it will be appended, as the `preview` of each yes option. A
    99: preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k>
    99: more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes
    100: typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable
    100: or refused, ask the same text, answers in parentheses, right after what the preview holds, and stop.
    0:
    100: **Write nothing until the human says yes.** "Change one" redrafts that one, "leave one out" drops it
    69: from the list, and either asks again. Approval is for this list only.
    0:

### Call 113

Command:
    grep -rn "With the argument\|Otherwise\*\*\|come back for Step 4\|tune.md\b" tests/*.py | grep -i setup | head
Exit: 0
Output:
    tests/test_retro.py:852:    assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "tune.md"}
    tests/test_skills.py:1645:    lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()
    tests/test_skills.py:1646:    assert len(lines) <= 70, f"setup's tune.md is {len(lines)} lines"

### Call 114

Command:
    sed -n 835,860p tests/test_retro.py; grep -n "branches" scripts/retro.py | head -5
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
        (root / "evals").mkdir()  # 313: the suite, which the plugin's own repo has
        assert set(_retro(root)["prose"]["skills"]["ship"]["branches"]) == beside
        setup = prose["skills"]["setup"]
        skill = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
        assert setup["lines"] == len(skill.splitlines())
        assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "tune.md"}
        assert prose["sdlc_py_lines"] > 1000


    def test_prose_counts_the_factory_s_skills_where_it_is_in_play(tmp_path: Path, monkeypatch) -> None:
        """508 R10: `prose.factory_skills` sizes each of the factory's skills as `skills` does its
        core's, `script_calls` counting `factory.py`, only where the factory is in play
        (`_factory_in_play()`), and leaves `prose.skills` as it was."""
        root = _repo(tmp_path)
    206:    their branch applies, are its `branches`, and its commands are counted across them all. And
    208:    skills' cases (`sdlc.has_cases()`), the branches only a suite calls for (`OWN_REPO_BRANCHES`)
    231:                **({"branches": {name: size(t) for name, t in side.items()}} if side else {}),
    4712:    `?:`'s branches, a `for`'s or `while`'s body, a `match`'s cases, a `try`'s handlers, `else`
    6661:    prompt: the host's working tree, index, stash and local branches are never touched. A

### Call 115

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/SKILL.md"); t = p.read_text()
    old = '''**With the argument `tune` or `register`**, complete or not, `Read` its side file in place of the
    drafts, `${CLAUDE_PLUGIN_ROOT}/skills/setup/tune.md` or `register.md` beside it (which says what
    Step 4 asks), or, with no `.sdlc/config.toml`, say to run `/sdlc:setup` first and stop.

    **Otherwise** (not `complete`, or the argument `product`, `project` or `reset`), `Read`
    `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now. `drafts.md` holds what `drift`'s lists mean,
    what each argument drafts, and Steps 1 to 3, which draft every file. Then come back for Step 4.
    '''
    new = '''**Otherwise `Read` a side file** in `${CLAUDE_PLUGIN_ROOT}/skills/setup/`: with the argument `tune`
    or `register`, complete or not, `tune.md` or `register.md` (with no `.sdlc/config.toml`, say to run
    `/sdlc:setup` first and stop); else (not `complete`, or the argument `product`, `project` or
    `reset`) `drafts.md`, which holds what `drift`'s lists mean, what each argument drafts, and Steps 1
    to 3, which draft every file. Then come back for Step 4, which `register.md` words for its own.
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    print(len(t.splitlines()))
    p = Path("tests/test_retro.py"); t = p.read_text()
    old = '''    assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "tune.md"}'''
    new = '''    assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "register.md", "tune.md"}'''
    assert t.count(old) == 1
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_skills.py "tests/test_retro.py::test_prose_counts_each_skill_and_its_branches" 2>&1 | grep -E "^FAILED|^E  |passed|failed|ERROR|no tests" | cut -c1-300 | head
Exit: 0
Output:
    150
    no tests ran in 0.70s

### Call 116

Command:
    grep -n "def test.*" tests/test_retro.py | awk -F: '$1<835 && $1>780' | tail -2
Exit: 0
Output:
    810:def test_open_changes_and_seeds_are_counted(tmp_path: Path, tag: str) -> None:
    831:def test_prose_counts_each_of_the_plugins_skills(tmp_path: Path, monkeypatch) -> None:

### Call 117

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills 2>&1 | grep -E "^FAILED|^E  |passed|failed" | cut -c1-300 | head
Exit: 0
Output:
    E       assert '`Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now' in '0 — See what\'s there (mechanical, no confirmation needed) ```bash cd "$(git rev-parse --show-toplevel)" && \\ uv run...nt drafts, and Steps 1 to 3, which draft
    FAILED tests/test_skills.py::test_setup_stops_when_readiness_says_complete - ...
    1 failed, 661 passed in 16.66s

### Call 118

Command:
    grep -n "def test_setup_stops_when_readiness_says_complete" -A22 tests/test_skills.py
Exit: 0
Output:
    1539-    step0 = _steps("setup")["0"]
    1540-    assert "**With `complete` true and no argument" in step0 and "`unset`" in step0
    1541-    assert "`Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now" in step0
    1542-    assert "`product`, `project` or `reset`" in step0
    1543-    drafts = _steps("setup", "drafts.md")
    1544-    assert set(drafts) == {"1", "2", "3"}, "Steps 1 to 3 are the drafts'"
    1545-
    1546-
    1547-def test_setup_refuses_a_stale_session_and_names_the_commit() -> None:
    1548-    """206 R12: Step 0 asks whether this session runs an older copy than is installed, and stops
    1549-    with `restart first`; the complete stop and the report give the commit for `uncommitted`."""
    1550-    steps = _steps("setup")
    1551-    step0 = " ".join(steps["0"].split())
    1552-    assert "sdlc.py update --installed" in step0
    1553-    assert "restart first: this session runs <running>, <installed> is installed" in step0
    1554-    assert "`restart_first`" in step0 and "`uncommitted`" in step0
    1555-    step6 = " ".join(steps["6"].split())
    1556-    assert "`uncommitted`" in step6
    1557-    assert (
    1558-        'git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"'

### Call 119

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/SKILL.md"); t = p.read_text()
    old = '''**Otherwise `Read` a side file** in `${CLAUDE_PLUGIN_ROOT}/skills/setup/`: with the argument `tune`
    or `register`, complete or not, `tune.md` or `register.md` (with no `.sdlc/config.toml`, say to run
    `/sdlc:setup` first and stop); else (not `complete`, or the argument `product`, `project` or
    `reset`) `drafts.md`, which holds what `drift`'s lists mean, what each argument drafts, and Steps 1
    to 3, which draft every file. Then come back for Step 4, which `register.md` words for its own.
    '''
    new = '''**Otherwise**, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now (not `complete`, or the
    argument `product`, `project` or `reset`), or, complete or not, `tune.md` or `register.md` beside
    it for the argument `tune` or `register` (with no `.sdlc/config.toml`, say to run `/sdlc:setup`
    first and stop). `drafts.md` holds what `drift`'s lists mean, what each argument drafts, and Steps
    1 to 3, which draft every file. Then come back for Step 4, which `register.md` words for its own.
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    print(len(t.splitlines()), max(len(l) for l in new.splitlines()))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_skills.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | cut -c1-300 | head
Exit: 0
Output:
    150 98
    661 passed in 14.70s

### Call 120

Command:
    grep -n "register on GitHub issues" docs/REFERENCE.md | head; grep -n "^#\+ .*register on GitHub issues" -A40 docs/REFERENCE.md | head -60
Exit: 0
Output:
    514:what landed while it waited is counted next time. With the register on GitHub issues, an
    1274:themselves, or, with the register on GitHub issues, what `sdlc.py entries` prints; a train's
    1277:**The register on GitHub issues: `[register] backend`.** Set `backend = "issues"` under
    1340:| `/sdlc-factory:spike <id>` ends with a yes | its findings appended as one `## From a spike, <day>` section, made into the ignored file when there was none; with the register on GitHub issues the spike is refused |
    1360:`landed`, nor, with the register on GitHub issues, a seed label, through `sdlc.py intake`. It
    1382:With the register on GitHub issues, an idea or a bug filed from an issue is held on that issue
    1484:`Close` commit (with the register on GitHub issues, it marks each taken in on its issue), not ship.

### Call 121

Command:
    sed -n 1277,1320p docs/REFERENCE.md
Exit: 0
Output:
    edits the comment in place; retiring marks it retired, takes the
    seed label off for `sdlc:retired`, and closes an idea's or a bug's issue (a theme's once it holds no
    nit). Ids are still `YYYY-MM-DD-N`, the next one counted over every comment GitHub holds, a retired
    or closed one's included; an id a teammate filed at the same moment is renamed to the next free
    one, and the report's `renamed` says so. Close files and retires a change's entries on GitHub in
    its `Close` step, which then holds no register path, and `/sdlc:intent <id>` (or the factory's
    `open-seed`) passes `new --seed <id>`, so an idea's or a bug's own issue becomes the change's,
    numbering it; a change dropped from one gives the issue back, open, as the seed.

    Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending`
    and then `done`, so a run stopped at any step and run again writes nothing twice and finishes. A
    reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers that
    only show read GitHub again at most every five minutes, and the board never asks, showing the copy
    as `status` last read it. Offline, `status` says how old the copy it shows is and why GitHub
    couldn't be reached, a write refuses, writing nothing, and `next-entry` gives no id. The
    issues filed this way are the register's, never intake's: triage passes over every one. When the
    base branch's `.sdlc/work/inbox.md` still holds entries, `status` and `vet` say how many and that
    moving them to issues is its own step; they are never read as the register.

    **Design notes, kept when an entry is filed.** An entry is short and committed; the discussion

### Call 122

Command:
    grep -n "Only the named steps push" -A30 AGENTS.md | grep -n "retrospective's or a setup refresh's\|RECORD_BRANCH_RE" ; grep -n "^\*\*The register: " -A14 AGENTS.md
Exit: 0
Output:
    12:390-  setup refresh's own branch alone (`RECORD_BRANCH_RE`), which the second deletes once merged, or
    224:**The register: `inbox_entries()`.** `.sdlc/work/inbox.md` is the one register of change requests,
    225-or GitHub issues by the base branch's `[register] backend` (558). Every entry is a seed, and its tag
    226-is its kind (`[idea]`, `[bug]` or `[nit]`), so say "seed" for any entry and "idea" for the kind. Ids
    227-come from `next_entry_ids()`, a space of their own. A reference is an id, bare, or a title, quoted
    228-(`ref_matches()`), but never match an entry by title alone. `sdlc.py` reads and changes it through
    229-one interface, `register_of()`'s backend: a skill reads with `entries` and hands `inbox-commit
    230---from` the approved text, never opening the file. `inbox-commit` (`cmd_inbox_commit()`) is the only
    231-code that commits the register alone, always on the base branch in the main checkout, so an entry
    232-never rides on a change's branch, where a drop would lose it and every landing would conflict on it.
    233-Release, publish and measuring never read it. What ship and the factory's landing file or retire is
    234-held in the change's `entries.md` (`held_entries()`) until close files it; design notes are never
    235-in it (`FILED_NOTES`). REFERENCE.md, *`.sdlc/work/` and worktrees*.
    236-
    237-**Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
    238-`Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:` trailer, on issues a comment,

### Call 123

Command:
    awk 'length > 100 {print FILENAME": "FNR": "length}' AGENTS.md docs/REFERENCE.md; git grep -n "retrospective's or a setup refresh\|retrospective or a setup refresh\|sdlc-setup-\|its own step\|2026-12-24-21\|retro-commit and setup-commit\|setup-commit and retro" -- README.md docs AGENTS.md scripts skills plugins guide templates defaults .sdlc/*.md
Exit: 0
Output:
    docs/REFERENCE.md: 3304: 119
    docs/REFERENCE.md: 3314: 121
    docs/REFERENCE.md: 3350: 172
    docs/REFERENCE.md: 3402: 101
    docs/REFERENCE.md: 3436: 127
    docs/REFERENCE.md: 3488: 140
    docs/REFERENCE.md: 3538: 101
    docs/REFERENCE.md: 3547: 117
    docs/REFERENCE.md: 3556: 112
    docs/REFERENCE.md: 3588: 149
    docs/REFERENCE.md: 3589: 122
    docs/REFERENCE.md: 3625: 109
    docs/REFERENCE.md:178:ran its own steps and hands the rest to you. It is read from the same base config as
    docs/REFERENCE.md:499:as a branch of its own, `sdlc-retro-<date>-<hex>` or `sdlc-setup-<hex>` (the hex is the commit's, so
    plugins/factory/README.md:704:  and the weight its caller held. A landing's build is its own step, `build`. The CPU is a lower
    plugins/factory/README.md:1623:may do unasked, give its own steps more of the machine, give its own park a longer deadline, turn
    plugins/factory/scripts/factory.py:12265:    after, `recheck`, its own step after the gate. Both after it holds an accept's weight in the
    plugins/factory/scripts/machine_pool.py:82:    its own steps more of the machine. A bad value or key is a warning that leaves the default."""
    scripts/closing.py:2982:    (`sdlc.RELEASE_BRANCH`) or to a retrospective's or a setup refresh's
    skills/close/SKILL.md:211:the base branch's `commands.land_deploy_handover` lists: the deploy ran its own steps and hands

### Call 124

Command:
    git show HEAD:AGENTS.md | awk 'length > 100 {print FNR": "length}'; sed -n 494,506p docs/REFERENCE.md; sed -n 2975,2990p scripts/closing.py
Exit: 0
Output:
    base branch and the remote are the ones the yes named: on a base branch that moved it makes the
    commit again, keeping its message and author date, a retrospective's register by entry (its seeds
    appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries
    still there); it refuses a conflict, and never overwrites a commit somebody else pushed to its
    # ------------------------------------------------ proposing, and bringing one up to date


    def _push_change(
        main: Path, remote: str, branch: str, sha: str, expected: str | None, trunk: str
    ) -> str | None:
        """Push the commit `sha` to a change's own branch on the remote, to the release's
        (`sdlc.RELEASE_BRANCH`) or to a retrospective's or a setup refresh's
        (`sdlc.RECORD_BRANCH_RE`), or with an empty `sha` delete that branch; why not, or None. The
        plugin's only forced push, and only this far: with a lease naming the exact commit expected
        there (`expected`, None for no branch yet), so a commit anyone else pushed since is refused and
        never lost, and never the base branch or a branch of another name. It never asks for a
        password either."""
        ours = sdlc.DIR_RE.match(branch) or branch == sdlc.RELEASE_BRANCH
        if branch == trunk or not (ours or sdlc.RECORD_BRANCH_RE.fullmatch(branch)):
            return (

### Call 125

Command:
    sed -n 506,520p docs/REFERENCE.md
Exit: 0
Output:
    still there); it refuses a conflict, and never overwrites a commit somebody else pushed to its
    branch; once GitHub has merged it, it fast-forwards the local base branch and deletes the branch,
    committing nothing. One of each goes at a time. A closed one is begun afresh, its text kept at its
    ref. How far each got is in `sdlc-records.json` in the git common dir, and `/sdlc:status` says what
    it waits on.

    **A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    its figures were counted to, and the next window starts there rather than at the merged commit, so
    what landed while it waited is counted next time. With the register on GitHub issues, an
    `Sdlc-Seeds: <ids>` line (`none` with none) follows it, naming the seeds the retrospective filed,
    which the next one's follow-through reads (*Retrospectives*). Where two merged retrospectives counted the same
    window, the next starts at the furthest either counted to. A teammate's still open bounds nothing
    until it merges: `retro-commit --check` lists it under `others`. One that lands while yours waits
    stops yours, which you then close on GitHub. Merged by squash or with a merge commit, there is no
    `Retrospective` commit on the base branch's line to start from: the run finishes, and says so.

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/REFERENCE.md"); t=p.read_text()
    old="""committing nothing. One of each goes at a time. A closed one is begun afresh, its text kept at its
    ref."""
    new="""committing nothing. One of each goes at a time. A closed one is begun afresh, its text kept at its
    ref. A register move (`/sdlc:setup register`) goes the same way, on `sdlc-register-<hex>`."""
    assert t.count(old)==1; p.write_text(t.replace(old,new),newline="\n")
    p=Path("scripts/closing.py"); t=p.read_text()
    old="""    (`sdlc.RELEASE_BRANCH`) or to a retrospective's or a setup refresh's
        (`sdlc.RECORD_BRANCH_RE`),"""
    new="""    (`sdlc.RELEASE_BRANCH`) or to a retrospective's, a setup refresh's or a register move's
        (`sdlc.RECORD_BRANCH_RE`),"""
    assert t.count(old)==1; p.write_text(t.replace(old,new),newline="\n")
    EOF
    git grep -n "setup register\|register --to" -- README.md docs/FEATURES.md docs/CONTRIBUTING.md | head; git grep -n "sdlc:setup tune\|setup tune" -- README.md docs/FEATURES.md docs/REFERENCE.md | head
Exit: 0
Output:
    README.md:91:Once some changes have closed, `/sdlc:setup tune` reads how they ran (gate times, waits, stops) and
    docs/FEATURES.md:81:- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and pr
    docs/REFERENCE.md:1098:### Fitting the settings to your history: `/sdlc:setup tune`
    docs/REFERENCE.md:1128:**`/sdlc:setup tune`** reads that and proposes three kinds of change, each citing its figure and

### Call 127

Command:
    grep -n "^- \*\*\`register\|^- \*\*\`setup\|^- \*\*\`retro-commit\|^- \*\*\`setup-commit\|^## " docs/FEATURES.md | head -30
Exit: 0
Output:
    52:## Vocabulary
    94:## Skills
    128:## Stages
    139:## Tiers
    145:## Impacts
    152:## Nits
    159:## Review passes
    172:## The board
    187:## Tracking documents
    202:## Trailers
    237:## The retro's figures

### Call 128

Command:
    sed -n 94,127p docs/FEATURES.md | cut -c1-400 | grep -n "setup\|register"; grep -n "issues register\|register on GitHub\|\`register\`" docs/FEATURES.md | cut -c1-300
Exit: 0
Output:
    9:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch (or, with the register on GitHub issues, written there), and keeps its design not
    10:- **`/sdlc:bug`**: files, retags or retires a bug in the register (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away), with its severity and the change that introduced it, and keeps its design notes when there is more
    19:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    20:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows. Specified: `skills/setup/
    21:- **`/sdlc:uninstall`**: takes setup's files and lines back out of a repo. Specified: `skills/uninstall/SKILL.md`. Depends on: `/sdlc:setup`.
    22:- **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Depends on: `/sdlc:setup`, `the update ch
    23:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only advi
    24:- **`output checks`**: what `sync`, `ship`, `close` and `inbox-commit` refuse before writing, wherever the change or entry was written: an intent without its `origin:`, its `serves:` (with a product doc), a filled Problem, Outcome or a T
    26:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers check
    31:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's se
    102:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch (or, with the register on GitHub issues, written there), and keeps its design n
    228:- **`Sdlc-Seeds`**: on a retrospective with the register on GitHub issues, the seeds it filed (`none` with none), which the next retrospective's follow-through reads, since the commit holds no register; none on a file register. Specifie

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("docs/FEATURES.md"); t=p.read_text()
    old="with `tune`, it fits the settings to what the repo's history shows. Specified: `skills/setup/SKILL.md`."
    new="with `tune`, it fits the settings to what the repo's history shows; with `register`, it moves the register from its file to GitHub issues, every entry under its own id, in one commit. Specified: `skills/setup/SKILL.md`."
    assert t.count(old)==1; p.write_text(t.replace(old,new),newline="\n")
    EOF
    grep -n "register" README.md | head -20
Exit: 0
Output:
    14:| `/sdlc:dashboard` | to watch it: a live board of every open change in your browser, on localhost, with the register's open seeds a click away and any seed the factory is drafting. Read-only |
    207:  the register skips that step: `/sdlc-factory:build <id>` opens and builds it behind one question,

### Call 130

Command:
    grep -n "^- \*\*R1[56]\|^\*\*R1[56]\|R15\|R16" .sdlc/work/589-register-moves-to-issues/spec.md | head; ls .sdlc/work/589-register-moves-to-issues/
Exit: 0
Output:
    70:15. **R15. Setup asks the question.** `/sdlc:setup register` runs `register --to github --check`, asks its `question` in setup's one WAIT with its `preview` on the yes option, and runs `register --to github --approved <key>` only after a
    71:16. **R16. The docs say how a register moves.** `docs/REFERENCE.md`'s *The register on GitHub issues* names `/sdlc:setup register`, the move's one commit, its pull-request path and that the notes stay local. `AGENTS.md`'s *Only the named
    143:- **Only the named steps push.** `_push_change()` keeps its callers. `_push_record()` and `_drop_record_branch()` now also push and delete a register move's own branch, because `RECORD_BRANCH_RE` widens to `sdlc-(?:retro-…|setup|registe
    144:- **`inbox-commit` is the only code that commits the register alone.** It still is. The move's commit holds the register file's removal together with the config, which is deliberate: the file and the setting never disagree on the base b
    intent.md
    plan.md
    runs
    spec.md

### Call 131

Command:
    grep -n "^READ_ONLY\|^ALLOW_RULES" scripts/sdlc.py; grep -n "sdlc.py register" scripts/sdlc.py | head; grep -n "register --to github\|register \*\|\`register\`" skills/setup/SKILL.md skills/setup/register.md
Exit: 0
Output:
    14846:READ_ONLY = (
    14851:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    skills/setup/SKILL.md:3:description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one pers
    skills/setup/SKILL.md:25:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register *)'
    skills/setup/SKILL.md:65:it for the argument `tune` or `register` (with no `.sdlc/config.toml`, say to run `/sdlc:setup`
    skills/setup/register.md:14:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register --to github --check
    skills/setup/register.md:40:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register --to github --approved <approves>

### Call 132

Command:
    sed -n 14846,14851p scripts/sdlc.py
Exit: 0
Output:
    READ_ONLY = (
        "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
        "drift", "next-entry", "bugs", "intake", "closes", "preflight", "nits", "findings", "groups",
        "tune",
    )  # fmt: skip
    ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]

### Call 133

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py checks 589 2>&1 | tail -20
Exit: 0
Output:
      "exists": true,
      "checks": [
        {
          "name": "Setup asks the move's question",
          "command": "grep -qF 'sdlc.py register --to github --check' skills/setup/register.md &&\ngrep -qF 'sdlc.py register --to github --approved <approves>' skills/setup/register.md &&\ngrep -qF '\"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py re
          "timeout": 300,
          "timeout_set": false
        },
        {
          "name": "The docs name the move",
          "command": "tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'Moving a register to GitHub issues: `/sdlc:setup register`.' &&\ntr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`Move the register to GitHub issues`' &&\ntr -s '
          "timeout": 300,
          "timeout_set": false
        }
      ],
      "problems": [],
      "warnings": [
        "checks.md: ## Setup asks the move's question: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ]
    }

### Call 134

Command:
    uv run --quiet --script scripts/sdlc.py checks 589 2>&1 | grep -A5 '"problems"'; git status --porcelain > /tmp/589-before.txt; SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 589 2>&1 | tail -15; git status --porcelain | diff - /tmp/589-before.txt && echo tree-unchanged
Exit: 0
Output:
      "problems": [],
      "warnings": []
    }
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
      "base": "12d6cf93c6cf0aba5587381abfcbb3596c728e1e",
      "problems": [],
      "warnings": []
    }
    tree-unchanged

### Call 135

Command:
    grep -ln "AGENTS.md\|agents_md" tests/*.py | tr '\n' ' '; echo; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    tests/test_archive.py tests/test_config_resolution.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_feature_map.py tests/test_host_cases.py tests/test_modules.py tests/test_preflight.py tests/test_pull_review.py tests/tes
    SDLC_CPUS=1

### Call 136

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_move.py tests/test_register_github.py tests/test_record_pull_request.py tests/test_record_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_setup_lifecycle.py tests/test_factory_docs.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills 2>&1 | tail -15
Exit: 0
Output:
    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 95%]
    ...................................                                      [100%]
    827 passed in 346.84s (0:05:46)

### Call 137

Command:
    grep -n "^def test_" tests/test_register_move.py tests/test_record_lifecycle.py | grep -i "move\|register\|config_edit\|leftover\|notes\|claimed\|next_entry\|preview\|check_lists\|refused\|proposed\|merged" 
Exit: 0
Output:
    tests/test_register_move.py:136:def test_the_check_lists_every_entry_and_writes_nothing(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:154:def test_the_preview_says_where_entries_go_and_who_reads_them(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:225:def test_a_refused_move_writes_nothing(tmp_path, gh, capsys, monkeypatch, case) -> None:
    tests/test_register_move.py:241:def test_a_key_from_another_register_is_refused(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:259:def test_a_move_files_every_entry_and_commits_once(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:285:def test_entries_after_a_move_read_as_the_file_did(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:315:def test_a_claimed_entry_stays_claimed_after_a_move(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:336:def test_next_entry_never_reuses_a_moved_id(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:349:def test_a_move_with_no_entries_only_sets_the_key(tmp_path, gh, capsys, text) -> None:
    tests/test_register_move.py:360:def test_no_leftover_is_named_after_a_move(tmp_path, gh, capsys, monkeypatch) -> None:
    tests/test_register_move.py:369:def test_local_notes_stay_and_are_read_after_a_move(tmp_path, gh, capsys) -> None:
    tests/test_register_move.py:388:def test_a_move_never_renames_an_entry(tmp_path, gh, capsys, monkeypatch) -> None:
    tests/test_register_move.py:422:def test_a_stopped_move_finishes_on_a_rerun_filing_nothing_twice(
    tests/test_register_move.py:444:def test_a_rerun_from_another_clone_files_nothing_twice(
    tests/test_register_move.py:482:def test_a_move_is_proposed_on_its_own_branch(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    tests/test_register_move.py:512:def test_a_merged_move_finishes_with_no_commit(tmp_path, fake, remote, capsys) -> None:
    tests/test_register_move.py:531:def test_a_proposed_move_follows_the_register_on_its_base(tmp_path, fake, remote, capsys) -> None:
    tests/test_record_lifecycle.py:93:def test_the_record_s_state(entry, answer, moved, state) -> None:
    tests/test_record_lifecycle.py:110:def test_a_register_move_goes_the_way_setup_does() -> None:
    tests/test_record_lifecycle.py:125:def test_its_command_makes_its_declared_moves_and_no_other(host, capsys, monkeypatch, kind) -> None:

### Call 138

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/589-register-moves-to-issues/plan.md"); t=p.read_text()
    reps=[
    ("""  - `_move_plan()`: the edit set against GitHub, read fresh.
    ""","""  - `_move_plan()`: `register_github.move_plan()` with the local notes it leaves behind.
      - `_move_terms()`, `_move_repo()`, `_move_file()` and `_move_commit()`: the key's terms, the
        repo the preview names, the filing and the two-path commit.
      - `_move_record()`: the pull-request path's hooks on `closing._RecordPr`.
    """),
    ("""  - Status prints the move in flight through `record_said()`.
    ""","""  - Status prints the move in flight through `record_said()`, as `register_move` (the
        `register_said` key was already taken).
    """),
    ("""  - The `move:<id>` send key, read by the move to tell its own filing from a clash.
    ""","""  - `move_plan()`: the edit set against GitHub, read fresh, and the read-back check (kept here
        rather than in `sdlc.py`, which never reads GitHub's comments itself:
        `tests/test_modules.py`).
      - `moving()`: the `move:<id>` send key, read by the move to tell its own filing from a clash.
    """),
    ("""  - `_RecordPr` gains `terms`, folded into the key, and two hooks a register move sets:
        `prepare`, run once the tip is known, and `before`, run after the yes and before the commit
        is made or made again.
      - `_remake_record()` gets a `register` branch: tip's tree, the config edited, the register gone.
    ""","""  - `_RecordPr` gains `terms`, folded into the key (`_approved()`), and four hooks a register
        move sets: `prepare`, run once the tip is known; `before`, run after the yes and before the
        commit is made or made again; `shown`, the question's own words; and `remade`, the paths the
        commit made again holds (the config edited, the register gone).
      - `_remake_record()` takes `remade` where set, and its tail moves into `_remade_on_tip()`.
    """),
    ("""  - Step 0 routes `register` to `register.md`.
      - Step 4 names the move's question.
    ""","""  - Step 0 routes `register` to `register.md`, in one paragraph with `tune`'s (the skill stays
        within 150 lines).
      - Step 4's question for a move is worded in `register.md`.
    """),
    ("""- `tests/test_record_lifecycle.py`: the register table goes the way setup's does, and
      `cmd_register_move` joins `PASSES_ON`.
    ""","""- `tests/test_record_lifecycle.py`: the register table goes the way setup's does, and
      `cmd_register_move` joins `PASSES_ON`; `_remade_on_tip` takes `_remake_record`'s reader key.
    - `tests/test_modules.py`, `tests/test_skills.py`, `tests/test_retro.py`: the new names in the
      lists they pin (closing's and register_github's entries, the register's namers, git-passed
      helpers, `_record_pr`'s callers, setup's side files).
    """),
    ("""  - `RECORDS` mentions, wherever a list of record kinds is restated.
    ""","""  - `RECORDS` mentions, wherever a list of record kinds is restated.
    - `docs/FEATURES.md`: setup's `register` argument. `scripts/closing.py`'s `_push_change()`
      docstring: a register move's branch.
    """),
    ]
    for a,b in reps:
        assert t.count(a)==1,a; t=t.replace(a,b)
    p.write_text(t,newline="\n")
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1
Exit: 0
Output:
    All checks passed!
    228 files already formatted
    [This command modified 1 file you've previously read: .sdlc/work/589-register-moves-to-issues/plan.md. Call Read before editing.]

### Call 139

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 589
Exit: 1
Output:
    remote-gate-time 63.892 tests/test_pr_reading.py
    remote-gate-time 5.665 tests/test_preflight.py
    remote-gate-time 3.694 tests/test_push.py
    remote-gate-time 1.074 tests/test_readiness.py
    remote-gate-time 4.584 tests/test_register_lands.py
    remote-gate-time 13.442 tests/test_release_lifecycle.py
    remote-gate-time 104.025 tests/test_release_pull_request.py
    remote-gate-time 14.834 tests/test_retro_hosts.py
    remote-gate-time 0.293 tests/test_risk.py
    remote-gate-time 20.370 tests/test_sdlc.py
    remote-gate-time 0.265 tests/test_session_temp.py
    remote-gate-time 2.722 tests/test_ship_rounds.py
    remote-gate-time 0.952 tests/test_short_questions.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_prompt_paths.py::test_no_prompt_assertion_guards_a_word_a_slug_can_hold - assert ["test_regist... not in told"] == []
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc] - AssertionError: sdlc.py: adapters not beside their handler: [('register', 'cmd_register_move', '_move_record')]
    FAILED tests/test_factory_seed.py::test_nothing_else_names_the_notes - AssertionError: ('sdlc.py', {'_move_plan', '_move_preview'}, set())
    FAILED tests/test_sdlc.py::test_core_never_calls_gh_itself[sdlc.py] - AssertionError: ['github.com'] belong in scripts/trackers/github.py
    Remote gate red (red at gate (1): pytest, gate (4): pytest, gate (2): pytest, gate (3): pytest): run 51947394535

### Call 140

Command:
    grep -n "github.com" scripts/sdlc.py | head; sed -n 400,415p tests/test_register_move.py; grep -n "def test_nothing_else_names_the_notes" -A40 tests/test_factory_seed.py | head -60
Exit: 0
Output:
    2592-
    2593-
    2594-# ---------------------------------------------------------------- 558 R18: through `sdlc`
    2595-
    2596-ON_ISSUES = f"""\
    2597-# Register
    2598-
    2599-## [{IDEA}] [idea] Keep reopened drafts on GitHub
    2600-
    2601-Read from the issues.
    2602-
    2603-## [{BUG}] [bug] The drafts list crashes on GitHub
    2604-
    2605-Severity: high
    2606-
    2607-It crashes.
    2608-
    2609-## [{NIT_2}] [nit] A draft's title isn't trimmed
    2610-
    2611-Theme: drafts

### Call 141

Command:
    grep -n "^NOTES_CODE\|^NOTES_RE" -A12 tests/test_factory_seed.py | head -40; grep -n "def _guards" -B5 -A30 tests/test_prompt_paths.py | head -60
Exit: 0
Output:
    106-    }
    107-    givers = _givers(tree)
    108-    found = []
    109-    for top in tree.body:
    110-        prompts = _prompt_names(top, givers)
    111-        for node in ast.walk(top):
    112-            if not isinstance(node, ast.Compare):
    113-                continue
    114-            left = node.left
    115-            for op, right in zip(node.ops, node.comparators, strict=True):
    116-                if isinstance(op, ast.NotIn):
    117-                    word = (
    118-                        left.value
    119-                        if isinstance(left, ast.Constant)
    120-                        else consts.get(left.id)
    121-                        if isinstance(left, ast.Name)
    122-                        else None
    123-                    )
    124-                    names = {n.id for n in ast.walk(right) if isinstance(n, ast.Name)}
    125-                    if isinstance(word, str) and SLUG_WORD.fullmatch(word) and names & prompts:

### Call 142

Command:
    grep -n "^PROMPT_NAMES\|^HOLDER_NAMES\|^SLUG_WORD" -A4 tests/test_prompt_paths.py; sed -n 2546,2560p tests/test_factory_seed.py; grep -n "told" tests/test_register_move.py
Exit: 0
Output:
    26-    """Outcome 1: under a worktree whose slug holds every guarded word, a builder's prompt holds
            "return_notes", "cmd_drop", "move_notes", "seed_notes", "cmd_entries", "cli_entries",
        },
        ROOT / "scripts" / "closing.py": {"_step_remove_notes"},
        # The register on GitHub issues posts a seed's notes on its issue (558 R14).
        ROOT / "scripts" / "register_github.py": {"", "post_notes"},
    }  # fmt: skip


    def _names_notes(path: Path) -> set[str]:
        """Each top-level name of a script whose lines, the comment above it included, name the
        notes."""
        import ast

        text = path.read_text(encoding="utf-8")
        ends = []
    410:    told = " ".join(out["refusals"])
    411:    assert code == 1 and "held on GitHub twice" in told and "issuecomment-7" not in told, out
    414:    assert len(ours) == 1 and str(ours[0]["url"].rsplit("-", 1)[1]) in told
    415:    assert "comment 7" in told

### Call 143

Command:
    sed -n 11640,11655p scripts/sdlc.py; grep -n "def _gh_calls" -A15 tests/test_sdlc.py; grep -n "def issues_url\|def repo\b\|def _repo\|nameWithOwner\|def slug" scripts/trackers/github.py scripts/register_github.py | head
Exit: 0
Output:
        return page.removeprefix("https://github.com/").removesuffix("/issues/") if page else "GitHub"


    2022:def _gh_calls(core: str) -> list[str]:
    2023-    # GitHub's closing keyword too: core writes the line the tracker hands it, never its own.
    2024-    return [needle for needle in ('"gh"', "_gh(", "github.com", "Closes #") if needle in core]
    2025-
    2026-
    2027-@pytest.mark.parametrize("script", CORE, ids=lambda p: p.name)
    2028-def test_core_never_calls_gh_itself(script: Path) -> None:
    2029-    """Every call to GitHub is the GitHub tracker's, so a host without it runs no GitHub code."""
    2030-    found = _gh_calls(script.read_text(encoding="utf-8"))
    2031-    assert not found, f"{found} belong in scripts/trackers/github.py"
    2032-    github = (TRACKERS / "github.py").read_text(encoding="utf-8")
    2033-    assert '"gh"' in github and "github.com" in github and "Closes #" in github
    2034-
    2035-
    2036-def _main_refs(source: str) -> list[str]:
    2037-    """Each string the code runs naming `main` as a ref, docstrings and `DEFAULT_TRUNK` aside."""
    scripts/trackers/github.py:550:    def issues_url(self, url: str) -> str | None:

### Call 144

Command:
    sed -n 530,575p scripts/trackers/github.py; grep -n "issues_url\|_move_repo" scripts/*.py | head
Exit: 0
Output:
            says; and git never asks for a password."""
            # git 2.50 leaves the remote's `HEAD` alone on a fetch that names its refspecs, with
            # `followRemoteHEAD` or without: it is said for a git that doesn't.
            try:
                out = subprocess.run(
                    ["git", "-C", str(self.home), "-c", f"core.hooksPath={os.devnull}",
                     "-c", f"remote.{remote}.followRemoteHEAD=never", "fetch", "--quiet", "--refmap=",
                     "--no-tags", "--no-write-fetch-head", "--no-prune", "--no-recurse-submodules",
                     "--no-auto-maintenance", remote, *specs],
                    capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                    env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
                )  # fmt: skip
            except OSError as e:
                return str(e)
            return (out.stderr.strip() or f"git exited {out.returncode}") if out.returncode else None

    scripts/board.py:553:        _ISSUES[url] = found.issues_url(url) if hasattr(found, "issues_url") else None
    scripts/sdlc.py:11648:def _move_repo(home: Path, cfg: dict) -> str:
    scripts/sdlc.py:11652:    page = found.issues_url(url) if hasattr(found, "issues_url") else None
    scripts/sdlc.py:11774:    repo = _move_repo(home, cfg)

### Call 145

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_register_move.py"); t=p.read_text()
    n=t.count("told"); assert n==4, n
    p.write_text(t.replace("told","refused"),newline="\n")
    p=Path("tests/test_factory_seed.py"); t=p.read_text()
    old="""    # The register on GitHub issues posts a seed's notes on its issue (558 R14).
        ROOT / "scripts" / "register_github.py": {"", "post_notes"},"""
    assert t.count(old)==1
    EOF
    grep -n '"return_notes", "cmd_drop"' -B2 -A2 tests/test_factory_seed.py; grep -n "^def cli_register\|^def cmd_register_move\|^def _move_record\|^@command(\"register\"" scripts/sdlc.py; grep -n "def test_each_command_sits_beside_its_handler" -A25 tests/test_registry.py | head -40
Exit: 0
Output:
    96-    after = {a.name: b.name for a, b in zip(functions, functions[1:], strict=False)}
    97-    misplaced = []
    98-    for name, entry in mod.COMMANDS.items():
    99-        adapter = _top(tree, entry.run.__name__)
    100-        called = {
    101-            node.func.id
    102-            for node in ast.walk(adapter)
    103-            if isinstance(node, ast.Call)
    104-            and isinstance(node.func, ast.Name)
    105-            and node.func.id.startswith("cmd_")
    106-            and node.func.id in defined
    107-        }
    108-        if len(called) == 1:
    109-            (handler,) = called
    110-            if after.get(handler) != adapter.name:
    111-                misplaced.append((name, handler, after.get(handler)))
    112-    assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
    113-
    114-
    115-def test_main_runs_a_stand_in_handler(monkeypatch, tmp_path) -> None:

### Call 146

Command:
    grep -n "told" tests/test_register_move.py; sed -n 11915,11935p scripts/sdlc.py
Exit: 0
Output:
    @command(
        "register",
        "move the base branch's register file to GitHub issues, behind one yes",
        arg("--to", required=True, choices=["github"], help="where the register goes: github"),
        arg("--check", action="store_true", help="write nothing: what it moves, and its question"),
        arg("--approved", help="the key `--check` printed with the question the person said yes to"),
    )
    def cli_register(root: Path, home: Path, args) -> int:
        return cmd_register_move(root, args.to, args.check, args.approved)


    def _load_updates():
        """`scripts/updates.py`, the update check, bound like closing: apart so a change to it reads
        that file alone."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_updates", PLUGIN_DIR / "scripts" / "updates.py"
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())

### Call 147

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_register_move.py"); t=p.read_text()
    p.write_text(t.replace("told","refused"),newline="\n")
    p=Path("scripts/sdlc.py"); t=p.read_text()
    lines=t.split("\n")
    # 1-based line numbers: _move_record starts 11835, cli decorator at 11915 ("@command(")
    start=11835-1
    end=next(i for i in range(start,len(lines)) if lines[i].startswith('@command(') and lines[i+1].strip()=='"register",')
    block=lines[start:end]
    assert block[0].startswith("def _move_record("), block[0]
    # strip trailing blank lines of block
    while block and block[-1]=="": block.pop()
    rest=lines[:start]+lines[end:]
    # insert before cmd_register_move
    j=next(i for i,l in enumerate(rest) if l.startswith("def cmd_register_move("))
    # check for decorator/comment lines directly above? ensure previous line blank
    assert rest[j-1]=="" and rest[j-2]=="", rest[j-3:j]
    new=rest[:j]+block+["",""]+rest[j:]
    p.write_text("\n".join(new),newline="\n")
    EOF
    grep -n "^def cli_register\|^def cmd_register_move\|^def _move_record\|^def _move_commit" scripts/sdlc.py; sed -n 11915,11922p scripts/sdlc.py
Exit: 0
Output:
    11705:def _move_commit(home: Path, report: dict, made: str, paths: list[str]) -> int:
    11719:def _move_record(
    11800:def cmd_register_move(
    11923:def cli_register(root: Path, home: Path, args) -> int:

    @command(
        "register",
        "move the base branch's register file to GitHub issues, behind one yes",
        arg("--to", required=True, choices=["github"], help="where the register goes: github"),
        arg("--check", action="store_true", help="write nothing: what it moves, and its question"),
        arg("--approved", help="the key `--check` printed with the question the person said yes to"),
    )

### Call 148

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1 && uv run --group dev pytest -q -p no:randomly tests/test_prompt_paths.py tests/test_registry.py tests/test_factory_seed.py::test_nothing_else_names_the_notes "tests/test_sdlc.py::test_core_never_calls_gh_itself" tests/test_register_move.py tests/test_modules.py tests/test_record_lifecycle.py 2>&1 | tail -4
Exit: 0
Output:
    All checks passed!
    228 files already formatted
    ........................................................................ [ 70%]
    ........................................................................ [ 94%]
    ..................                                                       [100%]
    306 passed in 132.43s (0:02:12)

### Call 149

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 589 2>&1 | tail -25
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/589-register-moves-to-issues/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 150

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 589
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/589-register-moves-to-issues/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 3acc34a6-bed7-4ef5-b6c2-dcb1366ba111
Task: mend
Replaced: d57e2a607bf98d64

### Call 1

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_register_move.py tests/test_register_github.py tests/test_record_pull_request.py tests/test_record_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_setup_lifecycle.py tests/test_factory_docs.py tests/test_retro.py::test_prose_counts_each_of_the_plugins_skills
Exit: 0
Output:
    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 60%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 95%]
    ...................................                                      [100%]
    827 passed in 437.28s (0:07:17)

### Call 2

Command:
    uv run --group dev ruff check scripts tests
Exit: 0
Output:
    All checks passed!

### Call 3

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompt_paths.py tests/test_registry.py tests/test_factory_seed.py::test_nothing_else_names_the_notes "tests/test_sdlc.py::test_core_never_calls_gh_itself"
Exit: 0
Output:
    ..............................                                           [100%]
    30 passed in 11.85s

