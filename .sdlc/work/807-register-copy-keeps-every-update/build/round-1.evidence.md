# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e7299652-2fa1-4bb6-a8c5-0385fc4db1d2
Task: build

### Call 1

Command:
    ls .sdlc/work/807-register-copy-keeps-every-update && cat .sdlc/work/807-register-copy-keeps-every-update/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Nits taken in: 2026-12-31-57, 2026-12-31-58, 2026-12-31-63.

    - **The lock.** Add a small context manager in `scripts/register_github.py` that takes an exclusive
      lock on a file of its own in the git common dir, through `closing.py`'s `_lock` and `_unlock`, which
      already cover Windows. Hold it around the load, change and save in `_touched()`, in `fresh()`'s
      failure branch and in `fresh()`'s closing save, and nowhere else. In `fresh()`, the GitHub reads
      finish before it is taken. A test for each pair (two `_touched()`, a `_touched()` against `fresh()`'s
      save, a `_touched()` against its failure save) puts the second between the first's load and its save,
      and fails without the lock. Another holds `_main_lock()` and shows a reading doesn't wait on it.
    - **The keys.** One helper says whether a key is an issue number `int()` takes (ASCII digits alone), and
      `_wrote()`, `ids_used()` and `adopting()` use it. Test each with a `'²'` key.
    - **The docstring.** `issue()` says four ways, and names `fresh()`'s.
    - **Uninstall.** `uninstall_plan()` keeps the one `guide_passage()` reading it already makes, and adds
      its `present` to the files it reads for `mentions`, each path once however it is written
      (`./AGENTS.md` and `AGENTS.md` are one). The uninstall skill and `docs/REFERENCE.md` say so. Test with
      a `CLAUDE.md` that only imports `docs/GUIDE.md`, the passage in the guide.
    ?? .sdlc/work/
    36059f86 Release 2.5.0
    396f4c1d Close 792-a-landing-finishes-every-close-it-started
    de75c41d A landing finishes every close it started, and the issue says the change landed

### Call 2

Command:
    wc -l scripts/register_github.py && grep -n "REGISTER_CACHE\|REGISTER_SENDS\|def \|isdigit\|_lock\|_unlock\|common_dir\|with no WAIT" scripts/register_github.py | head -120
Exit: 0
Stages: 0 0
Output:
    1003:    def post(self, ident: str, text: str, entry: dict) -> str | None:
    1010:        def call():
    1027:    def _url(self, number: int) -> str | None:
    1030:    def labels(self, number: int, entry: dict) -> str | None:
    1045:    def edit(self, ident: str, body: str, verb: str) -> str | None:
    1055:    def block(self, ident: str, entry: dict, after: dict[str, dict]) -> None:
    1071:    def retitle(self, number: int, ident: str, entry: dict, was: dict | None,
    1099:    def close(self, number: int, reason: str) -> str | None:
    1108:def write(home: Path, plan: dict):
    1155:def _update(run: _Run, ident: str, entry: dict, was: dict | None, text: str,
    1196:def _mark_moved(run: _Run, ident: str, new: int, source: dict, text: str, kind: str,
    1212:def _finish_move(run: _Run, ident: str, found: dict, kind: str, touched: set[int]) -> str | None:
    1226:def _retire(run: _Run, ident: str, was: dict | None, plan: dict, touched: set[int]) -> str | None:
    1263:def _shut(run: _Run, number: int, ident: str, taken: int | None, nit: bool,
    1285:def _settle(run: _Run, touched: set[int]) -> str | None:
    1312:def _renames(run: _Run, plan: dict) -> str | None:
    1375:def _reads_back(ident: str, chunk: str) -> str | None:
    1387:def move_plan(home: Path, text: str | None, retiring: bool = False) -> dict:
    1396:    `chunks` by id. Writes nothing but `REGISTER_CACHE`."""
    1445:def moving(home: Path, ids: list[str]) -> None:

### Call 3

Command:
    sed -n 1,280p scripts/register_github.py && sed -n 530,620p scripts/register_github.py
Exit: 0
Output:
    # The writes that set a value, `<kind>:<target>:<value>`, by kind, each to the kinds whose records
    # of another value for the same target it replaces once it is `done` (715): a post replaces the
    # edits of the comment it leaves behind.
    SETS = {
        "edit": ("edit",), "post": ("post", "edit"), "move": ("move",), "labels": ("labels",),
        "body": ("body",), "title": ("title",), "update": ("update", "set"), "set": ("update", "set"),
    }  # fmt: skip


    def _forget(home: Path, gone) -> None:
        """Take each record `gone(key, record)` says off `REGISTER_SENDS`."""
        held = sends(home)
        kept = {k: v for k, v in held.items() if not gone(k, v)}
        if len(kept) < len(held):
            _save(sdlc.main_root(home), REGISTER_SENDS, kept)


    def _supersede(home: Path, key: str) -> None:
        """Forget the records of every other value `key`'s write replaced (`SETS`), so a return to
        one is sent again; `key`'s own stays, so a rerun still skips it."""

### Call 4

Command:
    grep -n "def _lock\|def _unlock\|def _main_lock\|MAIN_LOCK\b\|MAIN_LOCK =" scripts/*.py | head; grep -n "def _lock" -A25 scripts/closing.py; grep -n "def _main_lock" -A30 scripts/closing.py; grep -n "with no WAIT" -B2 -A2 scripts/*.py plugins/factory/scripts/*.py | head -60
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py-4902-# runs, which writes the change's marker in the git common dir (`SHIP_MARKER`), never in a tree:
    scripts/sdlc.py:4903:# a write with no WAIT, state like the main lock, one file per change, so two ships never race.
    scripts/sdlc.py-4904-# Its `step` is one of `SHIP_STEPS`, in ship's order; `ship` removes it once it stamps the folder,
    scripts/sdlc.py-4905-# and one an interrupted ship left stops counting after `SHIP_STALE` seconds (`shipping_of()`).
    --
    scripts/sdlc.py-9436-# keeps each path's content as an unreferenced blob in the object store (`hash-object -w`), never a
    scripts/sdlc.py-9437-# stash or a commit: `git gc` prunes them in its own time, and a scope then falls back to full.
    scripts/sdlc.py:9438:# Both the rounds and the blobs are a write with no WAIT, state like the main lock.
    scripts/sdlc.py-9439-SHIP_ROUNDS = 3
    scripts/sdlc.py-9440-SHIP_STAMP = "%Y-%m-%dT%H:%M:%SZ"
    scripts/updates.py-43-
    scripts/updates.py-44-
    scripts/updates.py:45:# The update check's answer: a write with no WAIT, state like the main lock, in the git common
    scripts/updates.py-46-# dir, dirtying no checkout.
    scripts/updates.py-47-UPDATE_CACHE = "sdlc-update.json"
    plugins/factory/scripts/landing.py-1026-# What the landing last showed, by change, and the text its last question's preview names (510):
    plugins/factory/scripts/landing.py-1027-# the factory's own state in the git common dir, read here alone, written only by `land-check
    plugins/factory/scripts/landing.py:1028:# --asking` (`write_shown()`), never committed: a write with no WAIT, state like the main lock. A
    plugins/factory/scripts/landing.py-1029-# way to read the terms, never the terms.
    plugins/factory/scripts/landing.py-1030-LAND_SHOWN = "sdlc-factory-land-shown.json"

### Call 5

Command:
    grep -n "^def _lock\b\|^def _unlock\|def _lock(\|def _unlock(" -A14 scripts/closing.py | head -40; grep -n "with no WAIT\|NO_WAIT\|STATE_LIKE" tests/test_modules.py | head; grep -n "sdlc.closing\.\|closing\._lock" scripts/register_github.py scripts/sdlc.py | head
Exit: 0
Stages: 1 0
Output:
    3333:NO_WAIT = "a write with no WAIT, state like the main lock"
    3347:WRITES_WITH_NO_WAIT = (
    3408:    [(BEFORE_WAIT, WRITES_BEFORE_A_WAIT), (NO_WAIT, WRITES_WITH_NO_WAIT)],
    3428:        "# The made-up cache: a write with no WAIT, state like the\n"
    3439:    assert _unlisted(NO_WAIT, (), [source]) == ["made_up.py: MADE_UP_CACHE"]
    3450:        for path, name in WRITES_WITH_NO_WAIT
    3451:        if NO_WAIT not in _said_of(path, name)
    3453:    assert not missing, f"no {NO_WAIT!r} in {missing}"
    3457:    assert NO_WAIT in agents, "AGENTS.md gives the words to search for"

### Call 6

Command:
    grep -n "_lock\b\|_unlock\|def _lock\|_lock =" scripts/closing.py | head -20; sed -n 3330,3460p tests/test_modules.py
Exit: 0
Output:
        assert _unlisted(BEFORE_WAIT, (), [source]) == ["made_up.py: listed"]


    def test_each_write_with_no_wait_says_so() -> None:
        """695 (was 245 R19, 251 R17, 558 R22, 674 R12 on AGENTS.md's list): each write made with no
        WAIT at all says so beside its constant, the ship marker's review rounds and a deep diff's
        blobs included, in the words AGENTS.md gives to search for."""
        missing = [
            f"{path.name}: {name}"
            for path, name in WRITES_WITH_NO_WAIT
            if NO_WAIT not in _said_of(path, name)
        ]
        assert not missing, f"no {NO_WAIT!r} in {missing}"
        rounds = _said_of(SDLC_PY, "SHIP_ROUNDS")
        assert "review rounds" in rounds and "hash-object -w" in rounds, rounds
        agents = " ".join((ROOT / "AGENTS.md").read_text(encoding="utf-8").split())
        assert NO_WAIT in agents, "AGENTS.md gives the words to search for"


    CORES_READS_HEADING = "### What sdlc reads and writes of the factory's"

### Call 7

Command:
    grep -n "def _said_of" -A25 tests/test_modules.py; grep -n "register_github\|REGISTER_GITHUB" tests/test_modules.py | head -30; sed -n 80,135p scripts/closing.py; grep -n "closing\b\|closing =" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
        `factory.py`'s `_unlock()` does: a lock held past its use is the trap 309 hit."""
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_UN)


    # Each module is imported only where it exists: neither is at the top of the file.
    _lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)


    3224:    closing: dict[int, list[str]] = {}
    3228:                closing.setdefault(n, []).append(f"{rec['id']}-{rec['slug']}")
    3229:    for n, names in sorted(closing.items()):
    3478:    with closing._main_lock(home):
    3511:    closing `---` when there is none; every other line as it was, by `_stamp`'s rule. A text
    3528:    """`new`'s one line for `closing.pull_base()`'s report, or None for none to print."""
    3591:        pull = closing.pull_base(home, cfg)
    3717:    made = closing._ask_remote(home, "ls-remote", remote, "refs/heads/*")
    3781:    made = closing._ask_remote(home, "fetch", "-q", "--no-tags", remote, spec)
    3787:        entry, why = closing.proposed_entry(home, commit)

### Call 8

Command:
    sed -n 150,200p tests/test_modules.py; sed -n 580,620p tests/test_modules.py; sed -n 690,730p tests/test_modules.py
Exit: 0
Output:
            pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
            pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
            pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
            pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
            pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
            pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
            pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
            pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
            pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),
            pytest.param(FACTORY_PY, TRIAL_PY, TRIAL_NAMES, id="trial"),
        ],
    )
    def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
        """R1, R2: each named entry is defined in the module and not in the script, so the module's
        path in `[review] sensitive` names the code."""
        assert module.exists(), f"{module.name} is missing"
        in_script = names & _defined(_tree(script))
        missing = names - _defined(_tree(module))
        assert not in_script, f"{script.name} still defines {sorted(in_script)}"
        assert not missing, f"{module.name} lacks {sorted(missing)}"

### Call 9

Command:
    grep -n "def uninstall_plan" scripts/sdlc.py; grep -n "REGISTER_CACHE\|sdlc-register\|UPDATE_CACHE\|PR_CACHE" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    17932:def uninstall_plan(root: Path) -> dict:
    12647:    `REGISTER_CACHE`: what it moves, where, the config's diff, the question and the key its yes
    16332:# `pr_reading.PR_CACHE`. One host command runs under them:

### Call 10

Command:
    sed -n 17880,18010p scripts/sdlc.py; grep -n "def guide_passage" -A40 scripts/sdlc.py | head -60
Exit: 0
Stages: 0 0
Output:
    16478-        except (OSError, ValueError):
    16479-            continue
    16480-        if any(PASSAGE_RE.search(line) for line in text.splitlines()):
    16481-            present = Path(rel).as_posix()
    16482-            break
    16483-    # R3: the policy doc a session loads, else the first guide holding more than imports, else
    16484-    # the first file an import-only guide names, else the AGENTS.md setup creates.
    16485-    holds = {rel for rel, got in imports.items() if got is None}
    16486-    loaded = {*GUIDE_FILES, *(p for g in GUIDE_FILES for p in imports.get(g) or [])}
    16487-    order = [policy] if policy in loaded else []
    16488-    order += ["AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md"]
    16489-    target = next((g for g in order if g in holds), None)
    16490-    target = target or next((p for g in guides for p in imports.get(g) or []), "AGENTS.md")
    16491-    process = docs["process"] or CONFIG_KEYS["docs"]["process"]
    16492-    return {
    16493-        "present": present,
    16494-        "target": Path(target).as_posix(),
    16495-        "declined": docs["guide_passage"] is False,
    16496-        "text": GUIDE_PASSAGE.replace("{process}", process),
    16497-    }

### Call 11

Command:
    sed -n 18010,18070p scripts/sdlc.py; grep -n "def _guide_imports" -A30 scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    16445-    top, found = root.resolve(), []
    16446-    for line in lines:
    16447-        name = line[1:]
    16448-        if name.startswith("~") or PurePosixPath(name).is_absolute() or Path(name).is_absolute():
    16449-            continue
    16450-        try:
    16451-            found.append((root / rel).parent.joinpath(name).resolve().relative_to(top).as_posix())
    16452-        except ValueError:
    16453-            continue
    16454-    return found
    16455-
    16456-
    16457-def guide_passage(root: Path) -> dict:
    16458-    """Whether a guide file here says changes go through sdlc (795): `present`, the first guide
    16459-    file with a line naming `/sdlc:intent`, else None; `target`, the one file setup proposes the
    16460-    passage in; `declined`, the host's `docs.guide_passage = false`; `text`, `GUIDE_PASSAGE` for
    16461-    this repo's process doc. The guide files are the policy doc and `GUIDE_FILES`, each that only
    16462-    imports read as the files it imports, one level deep. Read as `land_unchosen()` reads, the
    16463-    files alone, so the hook can afford it: `readiness`'s `passage` item, `setup_nudge()`,
    16464-    `setup_writable()` and uninstall read it."""

### Call 12

Command:
    grep -n "mentions" tests/test_setup_lifecycle.py | head -20; grep -n "_touched\|def test.*wrote\|def _gh\|def _fake\|^def \|^@pytest.fixture" tests/test_register_github.py | head -80
Exit: 0
Stages: 0 0
Output:
    1092:def test_another_clone_files_again_past_a_strangers_copy(tmp_path, gh, capsys, monkeypatch) -> None:
    1115:def test_a_rerun_keeps_the_given_id_once_the_old_one_is_freed(
    1134:def test_a_given_id_taken_since_is_refused(tmp_path, gh, capsys, monkeypatch) -> None:
    1150:def test_an_id_a_close_gave_is_never_given_again(tmp_path, gh) -> None:
    1173:def test_close_reports_a_same_moment_rename(tmp_path, gh, capsys, monkeypatch, land, clash):
    1202:def test_a_check_shows_a_new_id_as_one_that_can_change(tmp_path, gh, capsys, monkeypatch, land):
    1222:def test_a_close_commit_names_a_new_id_only_when_it_is_final(
    1238:def _issues(state: dict) -> dict[int, dict]:
    1242:def _new(root: Path, capsys, slug: str, seed: str, worktree: bool = True) -> tuple[int, str]:
    1249:def test_a_seed_issue_becomes_the_change_issue(tmp_path, gh, capsys) -> None:
    1281:def test_the_file_register_takes_a_seed_as_any_change(tmp_path, gh, capsys) -> None:
    1290:def test_a_dropped_change_leaves_its_seed_open(tmp_path, gh, capsys, monkeypatch) -> None:
    1330:def _with_notes(root: Path) -> Path:
    1336:def _notes_out(root: Path, capsys, ident: str) -> str:
    1343:def test_notes_go_with_the_entry(tmp_path, gh, capsys, backend) -> None:
    1391:def test_triage_on_issues(tmp_path, gh, capsys) -> None:
    1440:def test_a_stopped_verdict_posts_once(tmp_path, gh, monkeypatch) -> None:
    1461:def _stopped(root: Path, key: str) -> None:
    1466:def test_a_stopped_verdict_is_posted_over_an_older_one(tmp_path, gh) -> None:
    1486:def test_a_stopped_verdict_with_spaced_words_posts_once(tmp_path, gh, monkeypatch) -> None:

### Call 13

Command:
    grep -n "783\|wrote" tests/test_register_github.py | head -40; sed -n 1,130p tests/test_register_github.py
Exit: 0
Output:
    def _holders(bug: str = BUG) -> list[dict]:
        """The register of ENTRIES as issues: the idea and the bug (`bug`) each on its own, the nits
        on one theme's issue."""
        entry = lambda n, cid, text: _comment(n, cid, sdlc.register_github.entry_comment(  # noqa: E731
            sdlc.ENTRY_RE.match(text.splitlines()[0]).group(1) + "-"
            + sdlc.ENTRY_RE.match(text.splitlines()[0]).group(2), text))  # fmt: skip
        return [
            _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
                   "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
            _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
                   "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, bug)]),
            _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
                   [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
                    entry(3, 5, NIT2)]),
        ]  # fmt: skip


    def _edit(root: Path, text: str) -> Path:

### Call 14

Command:
    sed -n 2868,3120p tests/test_register_github.py
Exit: 0
Output:
        _seeded(tmp_path, _holders())
        rg._touched(root, 1)
        real = rg._tracker

        class Writing:
            def __init__(self, tracker) -> None:
                self.tracker = tracker

            def __getattr__(self, name):
                return getattr(self.tracker, name)

            def issue(self, number):
                found = self.tracker.issue(number)
                rg._touched(root, number)
                return found

        monkeypatch.setattr(rg, "_tracker", lambda home: Writing(real(home)))
        rg.fresh(root)
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        assert "1" in json.loads(cache.read_text())["wrote"]

### Call 15

Command:
    grep -n "three ways" -B6 -A8 scripts/trackers/github.py; grep -n "closing" scripts/register_github.py | head; grep -n "def test_the_line\|_beside" tests/test_modules.py | head -5
Exit: 0
Stages: 0 0
Output:
    1166-                    found[i["number"]] = self._holder(i)
    1167-        return [found[n] for n in sorted(found)], None
    1168-
    1169-    def issue(self, number: int) -> tuple[dict | None, str | None]:
    1170-        """Issue `number` as GitHub has it now, in any state, as `_holder()` gives one: (issue,
    1171:        None), or (None, why). Read-only. The register reads it three ways: an issue someone filed,
    1172-        before it holds an entry there (`filed()`, 585); whether a write recorded as made landed,
    1173-        where the listing doesn't show it (`_shown()`, 737); and whether a post recorded as sent
    1174-        landed (`_post_once()`, 737)."""
    1175-        seen = self._view(str(int(number)), self.HOLDER_FIELDS)
    1176-        if seen is None:
    1177-            return None, f"gh issue view failed on #{int(number)}"
    1178-        return self._holder(seen), None
    1179-
    1535:    closing their own issue makes so: it can't be told. Raises `OSError` when it can't be read."""
    202:def _beside(name: str) -> list[Path]:
    508:def _factory_beside(name: str) -> list[Path]:
    522:        _beside("closing"),
    531:        _beside("land_change"),
    540:        _beside("land_release"),

### Call 16

Command:
    sed -n 630,680p tests/test_setup_lifecycle.py; tail -5 tests/test_register_github.py; grep -n "^import\|^from" tests/test_register_github.py
Exit: 0
Output:
        lines = [line.strip() for line in passage.splitlines() if line.strip()]
        assert "## Changes go through sdlc" in lines
        assert [line for line in lines if line not in listed] == []
        assert "# Guide" not in listed


    def _answer_off(root: Path, settings_value: object) -> None:
        """The host answered off; the shared settings hold `settings_value` as their attribution."""

        monkeypatch.setattr(rg, "_tracker", lambda home: Writing(real(home)))
        rg.fresh(root)
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        assert "1" in json.loads(cache.read_text())["wrote"]
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from pathlib import Path
    17:import pytest

### Call 17

Command:
    grep -n "^PASSAGE_RE\|^GUIDE_FILES\|^MENTIONS_RE\|^IMPORT_RE" -A2 scripts/sdlc.py; grep -n "def bare\|def _set_up" -A25 tests/test_setup_lifecycle.py | head -70
Exit: 0
Stages: 0 0
Output:
    616-    (root / ".gitignore").write_text(
    617-        "node_modules/\n.claude/worktrees/\n", encoding="utf-8", newline="\n"
    618-    )
    619-    (root / "AGENTS.md").write_text(
    620-        "# Guide\n\nRun /sdlc:intent first.\n", encoding="utf-8", newline="\n"
    621-    )
    622-    settings = json.loads((root / ".claude" / "settings.json").read_text(encoding="utf-8"))
    623-    _setup(root, settings)
    624-
    625-
    626-def _files(root: Path) -> dict[str, str]:
    627-    return {
    628-        p.relative_to(root).as_posix(): p.read_text(encoding="utf-8")
    629-        for p in root.rglob("*")
    630-        if p.is_file() and ".git" not in p.relative_to(root).parts
    631-    }
    632-
    633-
    634-@pytest.mark.portable
    635-def test_uninstall_leaves_the_pre_setup_tree(bare: Path, plugin: Path) -> None:

### Call 18

Command:
    cat >> tests/test_setup_lifecycle.py <<'EOF'


    def test_uninstall_lists_the_passage_in_an_imported_guide(bare: Path, plugin, capsys) -> None:
        """807: a passage in a guide `CLAUDE.md` only imports is listed by its own path and lines."""
        _set_up(bare)
        passage = sdlc.guide_passage(bare)["text"]
        (bare / "AGENTS.md").write_text("# Guide\n", encoding="utf-8", newline="\n")
        (bare / "CLAUDE.md").write_text("@docs/GUIDE.md\n", encoding="utf-8", newline="\n")
        (bare / "docs").mkdir()
        (bare / "docs" / "GUIDE.md").write_text(
            "# Guide\n\n" + passage, encoding="utf-8", newline="\n"
        )
        capsys.readouterr()
        sdlc.cmd_uninstall(bare, check_only=True)
        mentions = json.loads(capsys.readouterr().out)["mentions"]
        lines = [line.strip() for line in passage.splitlines() if line.strip()]
        assert {m["path"] for m in mentions} == {"docs/GUIDE.md"}
        assert [m["text"] for m in mentions] == lines
        assert mentions[0]["line"] == 3


    def test_uninstall_lists_a_line_once_however_its_path_is_written(
        bare: Path, plugin, capsys
    ) -> None:
        """807: the policy doc named `./AGENTS.md`, holding the passage, is read once."""
        _set_up(bare)
        config = bare / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8") + '[docs]\npolicy = "./AGENTS.md"\n'
        config.write_text(text, encoding="utf-8", newline="\n")
        capsys.readouterr()
        sdlc.cmd_uninstall(bare, check_only=True)
        mentions = json.loads(capsys.readouterr().out)["mentions"]
        assert [m["line"] for m in mentions] == [3], mentions
    EOF
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "imported_guide or however_its_path" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            capsys.readouterr()
            sdlc.cmd_uninstall(bare, check_only=True)
            mentions = json.loads(capsys.readouterr().out)["mentions"]
    >       assert [m["line"] for m in mentions] == [3], mentions
    E       AssertionError: [{'path': './AGENTS.md', 'line': 3, 'text': 'Run /sdlc:intent first.'}, {'path': 'AGENTS.md', 'line': 3, 'text': 'Run /sdlc:intent first.'}]
    E       assert [3, 3] == [3]
    E
    E         Left contains one more item: 3
    E         Use -v to get more diff

    tests/test_setup_lifecycle.py:1377: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_setup_lifecycle.py::test_uninstall_lists_the_passage_in_an_imported_guide
    FAILED tests/test_setup_lifecycle.py::test_uninstall_lists_a_line_once_however_its_path_is_written
    2 failed, 89 deselected in 0.63s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "imported_guide" 2>&1 | grep -E "^E" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert set() == {'docs/GUIDE.md'}
    E
    E         Extra items in the right set:
    E         'docs/GUIDE.md'
    E         Use -v to get more diff

### Call 20

Command:
    sed -n 18019,18030p scripts/sdlc.py
Exit: 0
Output:
        mentions = []
        guide = guide_passage(home)
        passage = {ln.strip() for ln in guide["text"].splitlines() if ln.strip()}
        read = [cfg["docs"]["policy"], *cfg["docs"]["context"], guide["present"]]
        for rel in dict.fromkeys(PurePosixPath(Path(r).as_posix()).as_posix() for r in read if r):
            path = home / rel
            if path and path.is_file():
                for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                    if MENTIONS_RE.search(line) or line.strip() in passage:
                        mentions.append({"path": rel, "line": n, "text": line.strip()})
        plan["mentions"] = mentions
        return plan

### Call 21

Command:
    python3 - <<'EOF'
    import re
    p="scripts/sdlc.py"; s=open(p).read()
    s=s.replace("""    for rel in dict.fromkeys(PurePosixPath(Path(r).as_posix()).as_posix() for r in read if r):
            path = home / rel
            if path and path.is_file():""","""    # One path however it is written: `Path` drops a leading `./`.
        for rel in dict.fromkeys(Path(r).as_posix() for r in read if r):
            path = home / rel
            if path.is_file():""")
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "uninstall" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ..................                                                       [100%]
    18 passed, 73 deselected in 1.64s

### Call 22

Command:
    sed -i '' 's/^import subprocess$/import subprocess\nimport threading/' tests/test_register_github.py 2>/dev/null; python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    if "import threading" not in s:
        s=s.replace("import subprocess\n","import subprocess\nimport threading\n",1)
    open(p,"w",newline="\n").write(s)
    EOF
    ls tests/test_register_github.py-* 2>/dev/null; grep -n "^import" tests/test_register_github.py
Exit: 0
Output:
    (eval):7: no matches found: tests/test_register_github.py-*
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:import threading
    18:import pytest
    [This command modified 1 file you've previously read: tests/test_register_github.py. Call Read before editing.]

### Call 23

Command:
    cat >> tests/test_register_github.py <<'EOF'


    # ---------------------------------------------------------------- 807: the copy's updates


    def _second_between(monkeypatch, at: int, second) -> list[threading.Thread]:
        """Run `second` on another thread right after this thread's `at`-th load of the copy, and
        give it half a second to finish before this thread saves: unlocked, it saves in between."""
        rg = sdlc.register_github
        real, seen, started = rg._load, [0], []

        def load(home, name):
            got = real(home, name)
            if name == rg.REGISTER_CACHE and threading.current_thread() is threading.main_thread():
                if seen[0] == at:
                    started.append(threading.Thread(target=second))
                    started[-1].start()
                    started[-1].join(0.5)
                seen[0] += 1
            return got

        monkeypatch.setattr(rg, "_load", load)
        return started


    def _failing_fresh(root: Path):
        def run() -> None:
            with pytest.raises(OSError):
                sdlc.register_github.fresh(root)

        return run


    @pytest.mark.parametrize(
        "case", ["touched, touched", "touched, fresh", "fresh, touched",
                 "touched, failed fresh", "failed fresh, touched"],
    )  # fmt: skip
    def test_two_updates_to_the_copy_at_once_keep_both(tmp_path, gh, monkeypatch, case) -> None:
        """807: the second update made between the first's load and its save is kept by the first's
        save: no `wrote` mark, no newer `holders` and no failure's `why` is lost."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        if "failed" in case:
            monkeypatch.setenv("FAKE_GH_FAIL", "list")
        first, second = case.split(", ")
        runs = {"touched": lambda: rg._touched(root, 7), "fresh": lambda: rg.fresh(root),
                "failed fresh": _failing_fresh(root)}  # fmt: skip
        other = {"touched": lambda: rg._touched(root, 8)}.get(second, runs[second])
        threads = _second_between(monkeypatch, 1 if first == "fresh" else 0, other)
        runs[first]()
        for thread in threads:
            thread.join()
        assert threads, "the second ran"
        kept = json.loads((sdlc.git_common_dir(root) / rg.REGISTER_CACHE).read_text())
        marks = {"touched": {"7", "8"}, "fresh": {"7"}, "failed fresh": {"7"}}
        assert marks[second if first == "touched" else first] | {"7"} <= set(kept["wrote"])
        if "failed fresh" in case:
            assert kept["why"], kept
        elif "fresh" in case:
            assert [h["number"] for h in kept["holders"]] == [1, 2, 3]


    def test_updating_the_copy_waits_on_no_landing(tmp_path, gh) -> None:
        """807: a reading and a register write's mark update the copy while another holds the main
        lock, as close does through its GitHub writes."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        held, done = threading.Event(), threading.Event()

        def landing() -> None:
            with sdlc.closing._main_lock(root):
                held.set()
                done.wait(10)

        holder = threading.Thread(target=landing)
        holder.start()
        assert held.wait(5)
        reader = threading.Thread(target=lambda: (rg._touched(root, 7), rg.fresh(root)))
        reader.start()
        reader.join(5)
        finished = not reader.is_alive()
        done.set()
        holder.join()
        reader.join()
        assert finished, "the copy waited on the main lock"


    def test_a_lock_that_can_t_be_made_leaves_the_copy_as_today(tmp_path, gh) -> None:
        """807: with no lock file to be had, the copy is still saved and nothing fails."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        (sdlc.git_common_dir(root) / rg.REGISTER_LOCK).mkdir()
        rg._touched(root, 7)
        assert len(rg.fresh(root)) == 3
        kept = json.loads((sdlc.git_common_dir(root) / rg.REGISTER_CACHE).read_text())
        assert "7" in kept["wrote"] and kept["holders"]


    def test_a_key_int_cant_read_is_no_key(tmp_path, gh) -> None:
        """807: a `'²'` key in the copy's `wrote` or the send record reads as if it weren't there."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        common = sdlc.git_common_dir(root)
        (common / rg.REGISTER_CACHE).write_text(
            json.dumps({"wrote": {"²": sdlc._checked_now()}}), encoding="utf-8"
        )
        sends = {"adopt:2026-12-01-1:²": {"state": "done"},
                 "given:012-reopen-drafts:2026-12-01-9": {"state": "done", "to": "2026-12-01-²"}}  # fmt: skip
        (common / rg.REGISTER_SENDS).write_text(json.dumps(sends), encoding="utf-8")
        assert len(rg.fresh(root)) == 3
        assert rg.adopting(root) == set()
        assert sorted(rg.ids_used(root, "2026-12-01")) == [1, 2, 3, 4]
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "807 or two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | grep -E "passed|failed|^E  |FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
                    "failed fresh": _failing_fresh(root)}  # fmt: skip
            marks = {"touched": {"7", "8"}, "fresh": {"7"}, "failed fresh": {"7"}}
            if "failed fresh" in case:
    E           KeyError: 'holders'
                     "touched, failed fresh", "failed fresh, touched"],
            if "failed" in case:
                    "failed fresh": _failing_fresh(root)}  # fmt: skip
            marks = {"touched": {"7", "8"}, "fresh": {"7"}, "failed fresh": {"7"}}
    E       AssertionError: assert {'7'} <= set()
    E
    E         Extra items in the left set:
    E         '7'
    ____ test_two_updates_to_the_copy_at_once_keep_both[touched, failed fresh] _____
    case = 'touched, failed fresh'
                     "touched, failed fresh", "failed fresh, touched"],
            if "failed" in case:
                    "failed fresh": _failing_fresh(root)}  # fmt: skip
            marks = {"touched": {"7", "8"}, "fresh": {"7"}, "failed fresh": {"7"}}
            if "failed fresh" in case:
    E           KeyError: 'why'

### Call 24

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    old='''    marks = {"touched": {"7", "8"}, "fresh": {"7"}, "failed fresh": {"7"}}
        assert marks[second if first == "touched" else first] | {"7"} <= set(kept["wrote"])
        if "failed fresh" in case:
            assert kept["why"], kept
        elif "fresh" in case:
            assert [h["number"] for h in kept["holders"]] == [1, 2, 3]
    '''
    new='''    assert set(kept["wrote"]) == ({"7", "8"} if second == "touched" == first else {"7"}), kept
        if "failed fresh" in case:
            assert kept.get("why"), kept
        elif "fresh" in case:
            assert [h["number"] for h in kept.get("holders", [])] == [1, 2, 3], kept
    '''
    assert old in s; s=s.replace(old,new)
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | grep -E "passed|failed|^E   |FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
            if "failed" in case:
                    "failed fresh": _failing_fresh(root)}  # fmt: skip
            if "failed fresh" in case:
    E           AssertionError: {'wrote': {'7': '2026-12-31T12:04:55.467235+00:00'}}
    E           assert [] == [1, 2, 3]
    E
    E             Right contains 3 more items, first extra item: 1
    E             Use -v to get more diff
                     "touched, failed fresh", "failed fresh, touched"],
            if "failed" in case:
                    "failed fresh": _failing_fresh(root)}  # fmt: skip
    E       AssertionError: {'checked': '2026-12-31T12:04:55+00:00', 'tried': '2026-12-31T12:04:55+00:00', 'why': None, 'holders': [{'number': 1, ...tle', ...}, {'number': 3, 'url': 'https://github.com/o/r/issues/3', 'state': 'OPEN', 'title': '
    E       assert set() == {'7'}
    E
    E         Extra items in the right set:
    E         '7'
    E         Use -v to get more diff
    ____ test_two_updates_to_the_copy_at_once_keep_both[touched, failed fresh] _____
    case = 'touched, failed fresh'
                     "touched, failed fresh", "failed fresh, touched"],

### Call 25

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | grep -E "passed|failed|FAILED|Error" | tail -12
Exit: 0
Stages: 1 0 0
Output:
                with suppress(OSError):
                raise OSError(f"GitHub couldn't be read: {why}")
    E           ValueError: invalid literal for int() with base 10: '²'
    scripts/register_github.py:221: ValueError
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[touched, touched]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[touched, fresh]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[fresh, touched]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[touched, failed fresh]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[failed fresh, touched]
    FAILED tests/test_register_github.py::test_a_lock_that_can_t_be_made_leaves_the_copy_as_today
    FAILED tests/test_register_github.py::test_a_key_int_cant_read_is_no_key - Va...
    7 failed, 1 passed, 191 deselected in 0.94s

### Call 26

Command:
    python3 - <<'EOF'
    p="scripts/register_github.py"; s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep("import json\nimport re\n","import json\nimport os\nimport re\n")
    rep('''REGISTER_SENDS = "sdlc-register-sends.json"
    ''','''REGISTER_SENDS = "sdlc-register-sends.json"
    # What `_copy_lock()` locks (807), beside the copy: a write with no WAIT, state like the main lock.
    REGISTER_LOCK = "sdlc-register.lock"
    ''')
    rep('''def _now() -> float:''','''@contextmanager
    def _copy_lock(home: Path):
        """An exclusive lock on `REGISTER_LOCK`, held only while `REGISTER_CACHE` is loaded, changed
        and saved, never around a call to GitHub, so two updates at once each keep the other's. Not
        `_main_lock()`, which close holds through its GitHub writes. A lock file that can't be had
        leaves the update unlocked, as it was before 807."""
        fd = None
        with suppress(OSError):
            fd = os.open(_common(home) / REGISTER_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
        if fd is None:
            yield
            return
        try:
            sdlc.closing._lock(fd)
            try:
                yield
            finally:
                sdlc.closing._unlock(fd)
        finally:
            os.close(fd)


    def _number(key: object) -> bool:
        """Whether `key` is an issue number `int()` reads: ASCII digits alone, never `'²'`."""
        return isinstance(key, str) and key.isascii() and key.isdigit()


    def _now() -> float:''')
    rep('''        with suppress(OSError):
                kept = _load(home, REGISTER_CACHE)
                _save(home, REGISTER_CACHE, {**kept, "tried": sdlc._checked_now(), "why": why,
                                             "wrote": _wrote(kept)})  # fmt: skip''','''        with suppress(OSError), _copy_lock(home):
                kept = _load(home, REGISTER_CACHE)
                _save(home, REGISTER_CACHE, {**kept, "tried": sdlc._checked_now(), "why": why,
                                             "wrote": _wrote(kept)})  # fmt: skip''')
    rep('''    with suppress(OSError):
            wrote = _wrote(_load(home, REGISTER_CACHE))''','''    with suppress(OSError), _copy_lock(home):
            wrote = _wrote(_load(home, REGISTER_CACHE))''')
    rep('''        if n.isdigit() and (t := _at(at))''','''        if _number(n) and (t := _at(at))''')
    rep('''    with suppress(OSError):
            home = sdlc.main_root(home)
            kept = _load(home, REGISTER_CACHE)''','''    home = sdlc.main_root(home)
        with suppress(OSError), _copy_lock(home):
            kept = _load(home, REGISTER_CACHE)''')
    rep('''on == day and n.isdigit():''','''on == day and _number(n):''')
    rep('''kind == "adopt" and number.isdigit():''','''kind == "adopt" and _number(number):''')
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[failed fresh, touched]
    FAILED tests/test_register_github.py::test_a_key_int_cant_read_is_no_key - as...
    3 failed, 5 passed, 191 deselected in 3.29s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | grep -E "^E  |FAILED" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'checked': '2026-12-31T12:05:24+00:00', 'tried': '2026-12-31T12:05:24+00:00', 'why': None, 'holders': [{'number': 1, ...tle', ...}, {'number': 3, 'url': 'https://github.com/o/r/issues/3', 'state': 'OPEN', 'title': '
    E       assert {'8'} == {'7'}
    E
    E         Extra items in the left set:
    E         '8'
    E         Extra items in the right set:
    E         '7'
    E         Use -v to get more diff
    E       AssertionError: {'tried': '2026-12-31T12:05:26+00:00', 'why': 'boom', 'wrote': {'8': '2026-12-31T12:05:26.678323+00:00'}}
    E       assert {'8'} == {'7'}
    E
    E         Extra items in the left set:
    E         '8'
    E         Extra items in the right set:
    E         '7'
    E         Use -v to get more diff
    E       assert [1, 1, 2, 2, 3, 4] == [1, 2, 3, 4]
    E
    E         At index 1 diff: 1 != 2
    E         Left contains 2 more items, first extra item: 3

### Call 28

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    old='''    assert set(kept["wrote"]) == ({"7", "8"} if second == "touched" == first else {"7"}), kept
    '''
    new='''    marks = {"7"} if first == "touched" else set()
        assert set(kept["wrote"]) == marks | ({"8"} if second == "touched" else set()), kept
    '''
    assert old in s; s=s.replace(old,new)
    s=s.replace('''    other = {"touched": lambda: rg._touched(root, 8)}.get(second, runs[second])''','''    other = lambda: rg._touched(root, 8) if second == "touched" else runs[second]()  # noqa: E731''')
    s=s.replace('''    runs = {"touched": lambda: rg._touched(root, 7), "fresh": lambda: rg.fresh(root),''','''    runs = {"fresh": lambda: rg.fresh(root),''')
    s=s.replace('''    threads = _second_between(monkeypatch, 1 if first == "fresh" else 0, other)
        runs[first]()''','''    threads = _second_between(monkeypatch, 1 if first == "fresh" else 0, other)
        rg._touched(root, 7) if first == "touched" else runs[first]()''')
    s=s.replace('''    assert sorted(rg.ids_used(root, "2026-12-01")) == [1, 2, 3, 4]''','''    assert sorted(set(rg.ids_used(root, "2026-12-01"))) == [1, 2, 3, 4]''')
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 191 deselected in 3.15s

### Call 29

Command:
    grep -n "def test_two_updates_to_the_copy" tests/test_register_github.py
Exit: 0
Output:
    3110:def test_two_updates_to_the_copy_at_once_keep_both(tmp_path, gh, monkeypatch, case) -> None:

### Call 30

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    start=s.index("def _failing_fresh(root: Path):")
    end=s.index("def test_updating_the_copy_waits_on_no_landing")
    new='''def _update(root: Path, what: str, number: int):
        """One update to the copy: a write's mark on issue `number`, a reading, or a failed one."""
        rg = sdlc.register_github

        def run() -> None:
            if what == "touched":
                rg._touched(root, number)
            elif what == "fresh":
                rg.fresh(root)
            else:
                with pytest.raises(OSError):
                    rg.fresh(root)

        return run


    @pytest.mark.parametrize(
        "case", ["touched, touched", "touched, fresh", "fresh, touched",
                 "touched, failed fresh", "failed fresh, touched"],
    )  # fmt: skip
    def test_two_updates_to_the_copy_at_once_keep_both(tmp_path, gh, monkeypatch, case) -> None:
        """807: the second update, made between the first's load and its save, is kept by the
        first's save: no `wrote` mark, no newer `holders` and no failure's `why` is lost. A reading's
        save is after its second load, the first having read `wrote` before GitHub."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        if "failed" in case:
            monkeypatch.setenv("FAKE_GH_FAIL", "list")
        first, second = case.split(", ")
        threads = _second_between(monkeypatch, int(first == "fresh"), _update(root, second, 8))
        _update(root, first, 7)()
        for thread in threads:
            thread.join()
        assert threads, "the second ran"
        kept = json.loads((sdlc.git_common_dir(root) / rg.REGISTER_CACHE).read_text())
        marks = {str(n) for n, what in ((7, first), (8, second)) if what == "touched"}
        assert set(kept["wrote"]) == marks, kept
        if "failed fresh" in case:
            assert kept.get("why"), kept
        else:
            assert [h["number"] for h in kept.get("holders", [])] == ([1, 2, 3] if "fresh" in case else []), kept


    '''
    s=s[:start]+new+s[end:]
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev ruff format tests/test_register_github.py tests/test_setup_lifecycle.py scripts/register_github.py scripts/sdlc.py >/dev/null; uv run --group dev ruff check tests/test_register_github.py tests/test_setup_lifecycle.py scripts/register_github.py scripts/sdlc.py; uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or waits_on_no_landing or can_t_be_made or int_cant_read" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (106 > 100)
        --> tests/test_register_github.py:3192:101
         |
    3190 |     )
    3191 |     sends = {"adopt:2026-12-01-1:²": {"state": "done"},
    3192 |              "given:012-reopen-drafts:2026-12-01-9": {"state": "done", "to": "2026-12-01-²"}}  # fmt: skip
         |                                                                                                     ^^^^^^
    3193 |     (common / rg.REGISTER_SENDS).write_text(json.dumps(sends), encoding="utf-8")
    3194 |     assert len(rg.fresh(root)) == 3
         |

    Found 1 error.
    ........                                                                 [100%]
    8 passed, 191 deselected in 6.73s
    [This command modified 1 file you've previously read: tests/test_register_github.py. Call Read before editing.]

### Call 31

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    old='''    sends = {"adopt:2026-12-01-1:²": {"state": "done"},
                 "given:012-reopen-drafts:2026-12-01-9": {"state": "done", "to": "2026-12-01-²"}}  # fmt: skip
    '''
    new='''    sends = {
            "adopt:2026-12-01-1:²": {"state": "done"},
            "given:012-reopen-drafts:2026-12-01-9": {"state": "done", "to": "2026-12-01-²"},
        }
    '''
    assert old in s; s=s.replace(old,new); open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev ruff format --check tests scripts && uv run --group dev ruff check tests scripts && git diff --stat
Exit: 0
Output:
    263 files already formatted
    All checks passed!
     scripts/register_github.py    |  44 ++++++++++++---
     scripts/sdlc.py               |  11 ++--
     tests/test_register_github.py | 127 ++++++++++++++++++++++++++++++++++++++++++
     tests/test_setup_lifecycle.py |  31 +++++++++++
     4 files changed, 202 insertions(+), 11 deletions(-)
    [This command modified 1 file you've previously read: tests/test_register_github.py. Call Read before editing.]

### Call 32

Command:
    git diff scripts/register_github.py
Exit: 0
Output:
             kept = _load(home, REGISTER_CACHE)
             # To the microsecond, so `fresh()` tells a write made since its read from the one it read.
             now = datetime.now(UTC).isoformat()
    @@ -548,7 +578,7 @@ def ids_used(home: Path, day: str) -> list[int]:
                         used.append(int(ident.rpartition("-")[2]))
         for key, held in sends(home).items():
             on, _, n = str(held.get("to") or "").rpartition("-")
    -        if key.startswith("given:") and on == day and n.isdigit():
    +        if key.startswith("given:") and on == day and _number(n):
                 used.append(int(n))
         return used

    @@ -572,7 +602,7 @@ def adopting(home: Path) -> set[int]:
         for key in sends(home):
             kind, _, rest = key.partition(":")
             number = rest.rpartition(":")[2]
    -        if kind == "adopt" and number.isdigit():
    +        if kind == "adopt" and _number(number):
                 found.add(int(number))
         return found

### Call 33

Command:
    python3 - <<'EOF'
    p="scripts/register_github.py"; s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old
        s=s.replace(old,new)
    rep('''    home = sdlc.main_root(home)
        with suppress(OSError), _copy_lock(home):
            kept = _load(home, REGISTER_CACHE)
            # To the''','''    with suppress(OSError):
            home = sdlc.main_root(home)
        with suppress(OSError), _copy_lock(home):
            kept = _load(home, REGISTER_CACHE)
            # To the''')
    rep('''    `_main_lock()`, which close holds through its GitHub writes. A lock file that can't be had
        leaves the update unlocked, as it was before 807."""''','''    `_main_lock()`, which close holds through its GitHub writes. A lock file that can't be had
        leaves the update unlocked, so neither a write nor a reading fails for it."""''')
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py tests/test_modules.py -x -n 4 2>&1 | tail -4
Exit: 0
Stages: 2 0
Output:
    FAILED tests/test_modules.py::test_every_write_saying_so_is_listed[no-wait]
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 437 passed in 72.35s (0:01:12)

### Call 34

Command:
    python3 - <<'EOF'
    p="tests/test_modules.py"; s=open(p).read()
    old='''    (REGISTER_GITHUB_PY, "REGISTER_CACHE"),
    '''
    assert s.count(old)==1
    s=s.replace(old,old+'''    (REGISTER_GITHUB_PY, "REGISTER_LOCK"),
    ''')
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_windows.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...................................................                      [100%]
    699 passed in 9.50s

### Call 35

Command:
    grep -n "mention\|policy\|context" skills/uninstall/SKILL.md | head -20; grep -n -i "uninstall" docs/REFERENCE.md | head; grep -rn "sdlc-register\.\|sdlc-register-sends" docs README.md AGENTS.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    48:- **`mentions`**: each line in the policy doc (`docs.policy`) or a context doc (`docs.context`)
    55:`left` and `mentions`. Say that `.claude/settings.json` is shared: the rules go for everyone who
    56:works in the repo. For each mention, say what it does now that the plugin is gone, so the human
    87:Say what was removed and what was left, and the mentions still to edit. End with the commit for
    12:- [After an update: refresh, reset, uninstall](#after-an-update-refresh-reset-uninstall)
    388:  Setup's record notes the object, and `/sdlc:uninstall` removes it only when it is still exactly
    1187:## After an update: refresh, reset, uninstall
    1355:**`/sdlc:uninstall`** removes what setup wrote: the committed files in `.sdlc/`, the plugin's
    3431:`Retrospective YYYY-MM-DD`, or setup's and uninstall's own subjects), or outside the loop:
    docs/CONTRIBUTING.md:583:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1634:Every write is recorded first, in `sdlc-register-sends.json` in the git common dir, as `sending` and
    docs/REFERENCE.md:1648:A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers

### Call 36

Command:
    sed -n 44,52p skills/uninstall/SKILL.md; sed -n 1355,1372p docs/REFERENCE.md; sed -n 1645,1662p docs/REFERENCE.md
Exit: 0
Output:
    - **`window`**: how many changes were read (`changes`, at most `of`), how many the factory built and
      how many were built by hand, and the first and last by name.
    entry in place of its own is recorded there too, before its first write, so a rerun files under that
    id and `next-entry` never gives it again; a rerun on a clone without the record finds the entry by
    its text.
    A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers
    that only show read GitHub again at most every five minutes, and the board never asks, showing the
    copy as `status` last read it. An entry just written shows at once all the same: for five minutes
    after a write, each reading reads the issues it touched directly, past a listing that lags, until
    the listing shows each as it read; an issue that can't be read keeps what the listing said. Offline,
    `status` says how old the copy it shows is and why GitHub couldn't be reached, a write refuses,
    writing nothing, and `next-entry` gives no id. The issues filed this way are the register's, never
    intake's: triage passes over every one. When the base branch's `.sdlc/work/inbox.md` still holds
    entries, `status` and `vet` say how many and the way on, a move: set `backend` back to `"file"`
    there, then run `/sdlc:setup register`. They are never read as the register.

    **Moving a register to GitHub issues: `/sdlc:setup register`.** A repo whose register is the file
    moves it with one yes. The question's preview names the repo the issues go on and lists every
    entry, where it goes and what is done with it, and says that each entry's text becomes a comment
    there, readable by anyone who can see the repo. `sdlc.py register --to github` then files every

### Call 37

Command:
    python3 - <<'EOF'
    def edit(p, old, new):
        s=open(p).read(); assert s.count(old)==1,(p,old); open(p,"w",newline="\n").write(s.replace(old,new))
    edit("skills/uninstall/SKILL.md",
    """- **`mentions`**: each line in the policy doc (`docs.policy`) or a context doc (`docs.context`)
      that names `/sdlc:`, `.sdlc/` or `.sdlc/work/`, or is a line of the guide passage setup drafts,
      by path and line number.""",
    """- **`mentions`**: each line in the policy doc (`docs.policy`), a context doc (`docs.context`) or
      the guide file holding the passage (a file `CLAUDE.md` only imports included) that names
      `/sdlc:`, `.sdlc/` or `.sdlc/work/`, or is a line of the guide passage setup drafts, by path and
      line number, each line once.""")
    edit("docs/REFERENCE.md",
    """`CLAUDE.md` (listing their lines that name the plugin, the passage's lines among them, *The guide
    passage*), the tracker's""",
    """`CLAUDE.md` (listing their lines that name the plugin, the passage's lines among them, *The guide
    passage*, and the passage's lines in a guide they only import), the tracker's""")
    edit("docs/REFERENCE.md",
    """the listing shows each as it read; an issue that can't be read keeps what the listing said. Offline,""",
    """the listing shows each as it read; an issue that can't be read keeps what the listing said. Two
    sessions updating the copy at once each keep the other's, under `sdlc-register.lock` beside it,
    held only while the copy is saved, never while GitHub is asked. Offline,""")
    edit("scripts/trackers/github.py",
    """None), or (None, why). Read-only. The register reads it three ways: an issue someone filed,
            before it holds an entry there (`filed()`, 585); whether a write recorded as made landed,
            where the listing doesn't show it (`_shown()`, 737); and whether a post recorded as sent
            landed (`_post_once()`, 737).\"\"\"""",
    """None), or (None, why). Read-only. The register reads it four ways: an issue someone filed,
            before it holds an entry there (`filed()`, 585); whether a write recorded as made landed,
            where the listing doesn't show it (`_shown()`, 737); whether a post recorded as sent
            landed (`_post_once()`, 737); and each issue a write touched lately, in a lagging
            listing's place (`fresh()`, 783).\"\"\"""")
    edit("scripts/register_github.py",
    """  at once, until the listing shows it as read.""",
    """  at once, until the listing shows it as read. Each update to the copy loads, changes and saves
      it under `REGISTER_LOCK` (807, `_copy_lock()`), never around a call to GitHub, so two at once
      each keep the other's.""")
    EOF
    grep -n "_post_once\|def filed\|def _shown" scripts/register_github.py scripts/trackers/github.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/register_github.py:923:    def _shown(self, number: int, shows) -> tuple[dict | None, str | None]:
    scripts/register_github.py:981:    def filed(self, ident: str, entry: dict) -> tuple[int | None, str | None]:
    scripts/register_github.py:1548:def filed_text(body: str) -> str | None:
    scripts/register_github.py:1556:def filed_from_itself(entry: dict, number: int) -> bool:
    scripts/register_github.py:1563:def filed_by_someone(root: Path, number: int) -> bool | None:
    scripts/register_github.py:1652:def _post_once(
    scripts/register_github.py:1692:        return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
    scripts/register_github.py:1868:        return _post_once(home, f"notes:{ident}:{_digest(text)}", number, f"{mark}\n{text}",
    scripts/trackers/github.py:1174:        landed (`_post_once()`, 737); and each issue a write touched lately, in a lagging

### Call 38

Command:
    git grep -n "sdlc-register\.json\|sdlc-ci\.json" -- ':!tests' ':!.sdlc/work' | grep -v "^scripts/register_github.py:3[0-9]:" | head -20; git grep -n "three ways" -- scripts docs README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:583:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/CONTRIBUTING.md:629:  caches the reading in `sdlc-ci.json` in the git common dir (`CI_CACHE`). A tracker without it
    docs/REFERENCE.md:1648:A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers
    docs/REFERENCE.md:2592:is cached in `sdlc-ci.json` in the git common dir, in no checkout: `status` reads again at most
    scripts/ci_reading.py:6:landing makes it a signal. Each reading is cached in `sdlc-ci.json` in the git common dir
    scripts/ci_reading.py:42:CI_CACHE = "sdlc-ci.json"
    scripts/register_github.py:114:REGISTER_CACHE = "sdlc-register.json"
    docs/REFERENCE.md:1724:once, in one of three ways:
    docs/REFERENCE.md:2974:(`bugs.rate.window.by_way`) gives all three ways. `cost` gives each way `tokens`, the median of
    docs/REFERENCE.md:3243:or changed and `look`s they cleared, and `per_change`; `questions`, their sum, split three ways,
    scripts/sdlc.py:16794:# copied, and `drift` compares three ways (the default now, that hash, the host's text) to tell

### Call 39

Command:
    python3 - <<'EOF'
    p="docs/CONTRIBUTING.md"; s=open(p).read()
    old="its reads cached in `sdlc-register.json` and its writes recorded in `sdlc-register-sends.json`, both in the git common dir;"
    new="its reads cached in `sdlc-register.json`, updated under `sdlc-register.lock`, and its writes recorded in `sdlc-register-sends.json`, all in the git common dir;"
    assert s.count(old)==1; open(p,"w",newline="\n").write(s.replace(old,new))
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_docs*.py tests/test_skills.py tests/test_setup_lifecycle.py -n 4 2>&1 | tail -2; ls tests | grep -i doc
Exit: 0
Stages: 0 0
Output:
    (eval):7: no matches found: tests/test_docs*.py
    test_factory_docs.py

### Call 40

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_skills.py tests/test_setup_lifecycle.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .........................                                                [100%]
    1105 passed in 7.48s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates" 2>&1 | grep -E "^E   .*assert|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
                     "touched, failed fresh", "failed fresh, touched"],
            if "failed" in case:
    E       assert {'7'} == {'7', '8'}
                     "touched, failed fresh", "failed fresh, touched"],
            if "failed" in case:
            if "failed fresh" in case:
    E           assert [] == [1, 2, 3]
                     "touched, failed fresh", "failed fresh, touched"],

### Call 42

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates" 2>&1 | tail -7
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[touched, touched]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[touched, fresh]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[fresh, touched]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[touched, failed fresh]
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[failed fresh, touched]
    5 failed, 194 deselected in 0.39s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "waits_on_no_landing" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the copy waited on the main lock
    E       assert False
    1 failed, 198 deselected in 5.13s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_made" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-7761/test_a_lock_that_can_t_be_made0/repo/.git/sdlc-register.json'
    1 failed, 198 deselected in 0.13s

### Call 45

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    old='''    rg._touched(root, 7)
        assert len(rg.fresh(root)) == 3
        kept = json.loads((sdlc.git_common_dir(root) / rg.REGISTER_CACHE).read_text())
    '''
    new='''    rg._touched(root, 7)
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        assert cache.is_file(), "the write's mark is saved"
        assert len(rg.fresh(root)) == 3
        kept = json.loads(cache.read_text())
    '''
    assert s.count(old)==1; open(p,"w",newline="\n").write(s.replace(old,new))
    EOF
    git diff --stat scripts/register_github.py
Exit: 0
Output:
     scripts/register_github.py | 45 +++++++++++++++++++++++++++++++++++++++------
     1 file changed, 39 insertions(+), 6 deletions(-)

### Call 46

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "can_t_be_made" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the write's mark is saved
    E       assert False
    E        +  where False = is_file()
    E        +    where is_file = PosixPath('<tmp>/pytest-of-<user>/pytest-7763/test_a_lock_that_can_t_be_made0/repo/.git/sdlc-register.json').is_file
    1 failed, 198 deselected in 0.25s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "int_cant_read" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E           ValueError: invalid literal for int() with base 10: '²'
    1 failed, 198 deselected in 0.14s

### Call 48

Command:
    python3 - <<'EOF'
    p="tests/test_register_github.py"; s=open(p).read()
    start=s.index("def test_a_key_int_cant_read_is_no_key")
    new='''@pytest.mark.parametrize("reader", ["fresh", "adopting", "ids_used"])
    def test_a_key_int_cant_read_is_no_key(tmp_path, gh, reader) -> None:
        """807: a `'²'` key in the copy's `wrote` or the send record reads as if it weren't there."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        common = sdlc.git_common_dir(root)
        (common / rg.REGISTER_CACHE).write_text(
            json.dumps({"wrote": {"²": sdlc._checked_now()}}), encoding="utf-8"
        )
        sends = {
            "adopt:2026-12-01-1:²": {"state": "done"},
            "given:012-reopen-drafts:2026-12-01-9": {"state": "done", "to": "2026-12-01-²"},
        }
        (common / rg.REGISTER_SENDS).write_text(json.dumps(sends), encoding="utf-8")
        reads = {
            "fresh": lambda: len(rg.fresh(root)),
            "adopting": lambda: rg.adopting(root),
            "ids_used": lambda: sorted(set(rg.ids_used(root, "2026-12-01"))),
        }
        try:
            got = reads[reader]()
        except ValueError as e:
            pytest.fail(f"{reader} stopped on the key: {e}")
        assert got == {"fresh": 3, "adopting": set(), "ids_used": [1, 2, 3, 4]}[reader]
    '''
    s=s[:start]+new
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "int_cant_read" 2>&1 | grep -E "Failed:|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           Failed: fresh stopped on the key: invalid literal for int() with base 10: '²'
    E           Failed: adopting stopped on the key: invalid literal for int() with base 10: '²'
    E           Failed: ids_used stopped on the key: invalid literal for int() with base 10: '²'
    3 failed, 198 deselected in 0.46s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "imported_guide" 2>&1 | grep -E "^E   .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert set() == {'docs/GUIDE.md'}
    1 failed, 90 deselected in 0.32s

### Call 50

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "however_its_path" 2>&1 | grep -E "^E   .*assert|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert [3, 3] == [3]
    1 failed, 90 deselected in 0.27s

### Call 51

Command:
    sh -ec "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/807-register-copy-keeps-every-update/checks.md | sed '1d;$d')" && echo CHECK OK; uv run --group dev pytest -q tests/test_register_github.py tests/test_setup_lifecycle.py -n 4 2>&1 | tail -1
Exit: 0
Output:
    CHECK OK
    292 passed in 77.70s (0:01:17)

### Call 52

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 807 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            issues = _on_issues(tmp_path)
            before = state(issues)
            code, report = _report(issues, capsys)
            assert code == 0 and report["themeless"] and report["unranked"]
            cache = sdlc.register_github.REGISTER_CACHE
    >       assert [f for f in state(issues)[3] if f[0] != cache] == [f for f in before[3] if f[0] != cache]
    E       AssertionError: assert [('COMMIT_EDI...1700891), ...] == [('COMMIT_EDI...1700891), ...]
    E
    E         Left contains one more item: ('sdlc-register.lock', 1798719299065973978)
    E         Use -v to get more diff

    tests/test_groom.py:775: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_groom.py::test_groom_writes_nothing - AssertionError: asser...
    1 failed, 12488 passed, 95 skipped in 564.85s (0:09:24)

### Call 53

Command:
    sed -n 760,780p tests/test_groom.py; git grep -n "REGISTER_CACHE" tests | grep -v test_register_github | head
Exit: 0
Stages: 0 0 0
Output:
        code, report = _report(root, capsys, [f"{GA} {GB}"])
        # 626 R4: its themeless and unranked parts read too, and still write nothing.
        assert code == 0 and report["themeless"] and report["unranked"]
        assert state(root) == before
        issues = _on_issues(tmp_path)
        before = state(issues)
        code, report = _report(issues, capsys)
        assert code == 0 and report["themeless"] and report["unranked"]
        cache = sdlc.register_github.REGISTER_CACHE
        assert [f for f in state(issues)[3] if f[0] != cache] == [f for f in before[3] if f[0] != cache]
        assert state(issues)[:3] == before[:3]


    def test_groom_names_each_groups_command(tmp_path: Path, capsys, monkeypatch) -> None:
        root = _groomed_repo(tmp_path)
    tests/test_board.py:5719:    cache = root / ".git" / sdlc.register_github.REGISTER_CACHE
    tests/test_groom.py:774:    cache = sdlc.register_github.REGISTER_CACHE
    tests/test_intake.py:196:    assert not (common / rg.REGISTER_CACHE).exists() and not (common / rg.REGISTER_SENDS).exists()
    tests/test_modules.py:178:    "labels_of", "status_line", "adopt", "seed_of", "give_back", "REGISTER_CACHE",
    tests/test_modules.py:3353:    (REGISTER_GITHUB_PY, "REGISTER_CACHE"),

### Call 54

Command:
    uv run --group dev ruff format --check tests/test_groom.py && uv run --group dev pytest -q tests/test_groom.py::test_groom_writes_nothing 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 file already formatted
    1 passed in 0.90s

## Run 2

Session: e7299652-2fa1-4bb6-a8c5-0385fc4db1d2
Task: fix

### Call 1

Command:
    sh -ec "$(sed -n '/^```sh$/,/^```$/p' .sdlc/work/807-register-copy-keeps-every-update/checks.md | sed '1d;$d')" && echo CHECK OK; git status --short
Exit: 0
Output:
    CHECK OK
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M scripts/register_github.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/uninstall/SKILL.md
     M tests/test_groom.py
     M tests/test_modules.py
     M tests/test_register_github.py
     M tests/test_setup_lifecycle.py
    ?? .sdlc/work/

