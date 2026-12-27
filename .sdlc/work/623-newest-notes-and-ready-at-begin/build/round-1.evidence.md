# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 252f43c1-fcd9-4bb1-b93d-6fe9bc68ae85
Task: build

### Call 1

Command:
    ls .sdlc/work/623-newest-notes-and-ready-at-begin && cat .sdlc/work/623-newest-notes-and-ready-at-begin/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Constraints

    - Only a trusted member's notes count, as today; an outsider's newer comment never replaces them.
    - 621's `post_notes()` rerun check keeps reading every notes comment.

    ## Open questions

    ## Approach

    In `scripts/register_github.py`'s `view()`, assign `out["notes"][m.group(2)] = {...}` for each
    trusted notes comment instead of `setdefault`, so the last in the oldest-first walk wins; its
    docstring says `notes` holds each entry's newest. In `plugins/factory/scripts/train.py`, wrap the
    default: `name in (state.get("ready_at_begin") or [])`. Add a test for each in
    `tests/test_register_github.py` and `tests/test_train.py`.

    Nits taken in: 2026-12-27-7, 2026-12-27-8.
    ?? .sdlc/work/623-newest-notes-and-ready-at-begin/
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way

### Call 2

Command:
    grep -n "notes" scripts/register_github.py | head -60; grep -n "ready_at_begin" -r plugins/factory/scripts/ tests/ | head -40
Exit: 0
Stages: 0 0
Output:
    419:    return view(fresh(root), adopting(root))["notes"].get(ident, {}).get("text", "")
    1278:        if not m or m.group(1) == "notes":
    1325:def _notes_posted(holders: list[dict], ident: str) -> set[str]:
    1326:    """The text of every notes comment a member wrote for seed `ident`, stripped: `view()` keeps
    1328:    mark = _mark("notes", ident)
    1338:def post_notes(home: Path, ident: str, text: str) -> tuple[str | None, str | None]:
    1339:    """Post seed `ident`'s design notes as a comment on its holder, once (R8's record): (its URL
    1347:            return None, f"{ident} isn't on GitHub, so its notes have nowhere to go"
    1350:            f"notes:{ident}:{_digest(text)}",
    1352:            f"{_mark('notes', ident)}\n{text}",
    1353:            lambda: text.strip() in _notes_posted(holders, ident),
    plugins/factory/scripts/train.py:657:        "ready_at_begin": [r["change"] for r in ready],
    plugins/factory/scripts/train.py:2542:    state has no `ready_at_begin`; else None."""
    plugins/factory/scripts/train.py:2545:    if not isinstance(state.get("ready_at_begin"), list):
    plugins/factory/scripts/train.py:2565:    if name in state.get("ready_at_begin") or []:
    tests/test_train_lifecycle.py:293:    state["ready_at_begin"] = [NEXT]
    tests/test_train.py:7805:    # 604 R7: a state from 596 on, but begun before 604 (no `ready_at_begin`), takes no addition.
    tests/test_train.py:7811:    state.pop("ready_at_begin")
    tests/test_train.py:8853:    state.pop("ready_at_begin")
    tests/test_prompts.py:448:        "base": "main", "by": "person", "ready_at_begin": ["006-landed", *names],

### Call 3

Command:
    sed -n 295,345p scripts/register_github.py; sed -n 1320,1340p scripts/register_github.py; sed -n 2530,2600p plugins/factory/scripts/train.py
Exit: 0
Output:
        landing. In order: a train that takes none (`_no_additions()`, R7); a line that names no
        change; `_join_refusal()` (R2); each change its `depends_on:` names in this train and not
        ejected, or closed on the base branch (R5); the train's live, proposed and landed changes past
        `[land] batch` with it (R6); then any exclusion or signal of `land-check`'s own per-change
        reading, its probe left to `land --by auto` (R3)."""
        if why := _no_additions(state):
            return None, ("refused", why)
        if isinstance(ident, dict):
            return None, ("refused", f"ADD: {ident['unread']} names no change")
        r, why = _join_refusal(state, ready, lines, ident)
        if why:
            return None, ("refused", why)
        name, base = r["change"], state["base"]
        member_state = factory.run_records.member_state
        kept = [n for n in state["order"] if member_state(state, n) != "ejected"]
        closed = list(factory.closes(main, base)[0]) if r["depends_on"] else []
        for dep in r["depends_on"]:
            if not any(factory.names_change(n, dep) for n in kept + closed):
                why = f"{name} depends on {dep}, which is neither in this train nor closed on {base}"
                return r, ("refused", why)

### Call 4

Command:
    grep -n "_join_refusal\|def test.*addition" tests/test_train.py | head -30; grep -n "notes" tests/test_register_github.py | head -40
Exit: 0
Stages: 0 0
Output:
    857:    source = _with_notes(root)
    858:    code, report = _commit(root, capsys, source, notes=["2026-12-02-1"])
    860:    (said,) = report["notes"]
    862:    assert not (source.parent / "2026-12-02-1.notes.md").exists(), "moved, not copied"
    864:        assert Path(said["path"]) == sdlc.filed_notes(sdlc.main_root(root), "2026-12-02-1")
    868:            "<!-- sdlc:notes:2026-12-02-1 -->\n" + NOTES
    871:        assert not sdlc.filed_notes(sdlc.main_root(root), "2026-12-02-1").exists()
    873:    assert _notes_out(root, capsys, "2026-12-02-1") == NOTES
    874:    assert _notes_out(root, capsys, "2026-12-01-1") == ""
    875:    # take-notes reads them where they are kept, into the change that takes the seed.
    885:    assert sdlc.cmd_take_notes(root, tree.name[:3]) == 0, capsys.readouterr()
    887:    assert taken["notes"] == ["2026-12-02-1"], taken
    1002:def test_stopped_notes_are_posted_over_older_ones(tmp_path, gh) -> None:
    1003:    """621: the entry holds older notes; a run stopped after `sending` and before the new notes
    1007:    mark = "<!-- sdlc:notes:2026-12-01-1 -->\n"
    1009:    holders[0]["comments"].append(_comment(1, 7, mark + "Old notes.\n"))
    1011:    text = "New notes.\n"
    1012:    _stopped(root, f"notes:2026-12-01-1:{rg._digest(text)}")
    1014:        url, why = rg.post_notes(root, "2026-12-01-1", text)
    1017:    assert bodies == [mark + "Old notes.\n", mark + text], bodies

### Call 5

Command:
    sed -n 960,1025p tests/test_register_github.py; grep -n "^def _comment\|^def _holder\|^def _issue\|rg.view(" tests/test_register_github.py | head; sed -n 8600,8660p tests/test_train.py; sed -n 8725,8745p tests/test_train.py
Exit: 0
Output:
        assert readings[-1]["landed"] == names[:2], readings[-1]


    @needs_uv
    def test_autopilots_train_takes_no_addition(tmp_path, capsys, monkeypatch) -> None:
        """604 R7: a train begun `--by autopilot` refuses every addition, and lands its batch."""
        monkeypatch.setattr(factory, "by_refusal", lambda *a: None)
        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
        root, trees, names = _of_two(tmp_path, capsys, by="autopilot")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
        assert _adds(readings) == [
            {"change": names[2], "outcome": "refused: autopilot's train takes no addition"}
        ]
        assert readings[-1]["landed"] == names[:2], readings[-1]


    @needs_uv
    def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:
        """604 R8: a call that ends in a stop takes none of its additions: a `STOP` ruling the train
        acts on, and a reply the records ledger doesn't vouch for."""

### Call 6

Command:
    grep -n "^def _ready\|^def _repo\|^def _begin\|^def _state_file\|^needs_uv\|^factory = \|^train = \|factory.train\b" tests/test_train.py | head; grep -n "def ready" plugins/factory/scripts/parking.py; sed -n 7800,7830p tests/test_train.py
Exit: 0
Output:
        state.pop("ready_at_begin")
        path.write_text(json.dumps(state), encoding="utf-8")
        readings = drive_train(factory, root, capsys, marshal=_ruling(plan=_ruling_adding("003")))
        assert _adds(readings) == [
            {"change": names[2], "outcome": f"refused: {factory.train.NO_ADDITION_BEFORE}"}
        ]
        assert readings[-1]["landed"] == names[:2], readings[-1]


    def _marshal_called(tmp_path: Path, capsys, n: int = 2) -> tuple[Path, list[Path], dict]:
        """A train of `n` begun and read to its plan's call, the marshal not yet run."""
        root, trees = _three(tmp_path, check="true", n=n)
        _begin(root, capsys)
        readings = drive_train(factory, root, capsys, until=lambda r: r["next"] == "marshal")
        return root, trees, readings[-1]


    @needs_uv
    def test_the_marshal_runs_fresh_and_files_a_vouched_reply(tmp_path, capsys, monkeypatch) -> None:
        """596 R3: `agent <NNN> --task marshal` runs the marshal in a fresh session (`--session-id`,

### Call 7

Command:
    sed -n 826,870p tests/test_train.py; grep -n "factory.parking.ready" tests/test_train.py | head -3; sed -n 86,125p tests/test_register_github.py
Exit: 0
Output:
    def _seeded(tmp_path: Path, issues: list[dict]) -> None:
        """The fake GitHub holding `issues`, its clock past every comment they hold."""
        (tmp_path / "gh.json").write_text(
            json.dumps({"issues": issues, "calls": [], "clock": 100}), encoding="utf-8"
        )


    def _holders() -> list[dict]:
        """The register of ENTRIES as issues: the idea and the bug each on its own, the nits on one
        theme's issue."""
        entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731
            sdlc.ENTRY_RE.match(text.splitlines()[0]).group(1) + "-"
            + sdlc.ENTRY_RE.match(text.splitlines()[0]).group(2), text))  # fmt: skip
        return [
            _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
                   "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
            _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
                   "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, BUG)]),
            _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
                   [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),

### Call 8

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
                return None, f"{member} is in this train already ({said})"
            r = next((r for r in ready if factory.names_change(r["change"], ident)), None)
            if r is None:
                return None, f"{ident} isn't ready to land"
            name, tree = r["change"], Path(r["worktree"])
    >       if name in state.get("ready_at_begin") or []:
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: argument of type 'NoneType' is not iterable

    plugins/factory/scripts/train.py:2565: TypeError
    ----------------------------- Captured stdout call -----------------------------
      created  worktree <tmp>/pytest-of-<user>/pytest-1697/test_a_join_check_reads_a_stat0/host/.claude/worktrees/001-aa  (branch 001-aa, from main, main checkout /private/var/folders/77/7hp
      created  <tmp>/pytest-of-<user>/pytest-1697/test_a_join_check_reads_a_stat0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/intent.md  (plugin template)

    ■ 001-aa — tier 1, stage: plan
        next: fill in <tmp>/pytest-of-<user>/pytest-1697/test_a_join_check_reads_a_stat0/host/.claude/worktrees/001-aa/.sdlc/work/001-aa/intent.md (Problem → Outcome → Approach)
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_an_entrys_newest_notes_are_read - ...
    FAILED tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin
    2 failed in 2.13s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read 2>&1 | grep -E "^E " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Old notes.\n' == 'New notes.\n'
    E
    E         - New notes.
    E         + Old notes.

### Call 10

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin tests/test_register_github.py::test_stopped_notes_are_posted_over_older_ones tests/test_register_github.py::test_notes_go_with_the_entry 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .....                                                                    [100%]
    5 passed in 2.08s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'Old notes.\n' == 'New notes.\n'
    E
    E         - New notes.
    E         + Old notes.
    E       TypeError: argument of type 'NoneType' is not iterable
    2 failed in 0.61s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_register_github.py::test_an_entrys_newest_notes_are_read tests/test_train.py::test_a_join_check_reads_a_state_with_no_ready_at_begin
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.61s

### Call 13

Command:
    git diff --stat && git grep -n "keeps only the first\|setdefault(" -- scripts/register_github.py docs README.md | head
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/train.py |  2 +-
     scripts/register_github.py       | 21 +++++++++------------
     tests/test_register_github.py    | 16 ++++++++++++++++
     tests/test_train.py              | 10 ++++++++++
     4 files changed, 36 insertions(+), 13 deletions(-)
    scripts/register_github.py:294:    out["retired"].setdefault(ident, {"issue": holder["number"], "comment": comment["id"]})
    scripts/register_github.py:321:            out["nits"].setdefault(theme, []).append(h["number"])
    scripts/register_github.py:362:            out["seeds"].setdefault(held, h["number"])
    scripts/register_github.py:369:            out["seeds"].setdefault(said.group(1), h["number"])
    scripts/register_github.py:611:            self.view["nits"].setdefault(theme, []).append(held["number"])
    scripts/register_github.py:682:        self.view["issues"].setdefault(held["number"], {
    scripts/register_github.py:1017:        held.setdefault(f"move:{ident}", {"state": "done"})

### Call 14

Command:
    git grep -n -i "notes comment\|first notes\|oldest notes" -- docs README.md plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 623 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/623-newest-notes-and-ready-at-begin/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    623-newest-notes-and-ready-at-begin: the remote gate warns: the gate mirror's Actions budget runs out in about 0.9 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $56 would carry it there

### Call 16

Command:
    ls .sdlc/work/623-newest-notes-and-ready-at-begin/build 2>/dev/null; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/train.py
     M scripts/register_github.py
     M tests/test_register_github.py
     M tests/test_train.py
    ?? .sdlc/work/623-newest-notes-and-ready-at-begin/

