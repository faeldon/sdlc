# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: edceab96-b88d-4752-bca3-8d2fcbecdafe
Task: build

### Call 1

Command:
    ls .sdlc/work/799-*/ && cat .sdlc/work/799-*/*.md && git log --oneline -3 && git status --short
Exit: 0
Output:
    **Changelog.** `_resolve_units()` replaces `{name}` in a named unit's `changelog`, its own or the one it
    takes from `[release]`, with the unit's name. It is a plain text replacement, so any other brace in a
    path stays as it is. Everything that reads a unit's changelog already goes through there: the step that
    writes it, the check for a shared file, and the record a release through a pull request keeps.

    `_add_section()` returns why it couldn't read or write the file, after calling `_restore_release()`, as
    `_after_bump()` does. The put-back must itself cope with a path whose folder isn't there. No missing
    folder is created: a wrong path should be said, not made.

    **Register.** `fresh()` stamps its reading when it starts asking GitHub, not after, and saves that as
    `checked`. Under the lock, it loads the copy: if the copy is whole, and its `checked` is later than this
    reading's and not in the future, another reading asked GitHub later, so the copy is left as it is,
    `wrote` included. Otherwise it saves as today. The stamp needs to be finer than a second, or two readings
    in the same second tie. The caller still gets a reading GitHub gave.

    The existing two-updates test gains a case with two readings, the older one saving last.
    66b679bc Close 807-register-copy-keeps-every-update
    7eba507b The register's copy keeps every update, and uninstall lists a passage in an imported guide
    fbd5e991 Close 797-own-fork-pull-request-waits-on-review
    ?? .sdlc/work/

### Call 2

Command:
    grep -n "_resolve_units\|def _add_section\|def _restore_release\|def _after_bump" scripts/*.py | head -30; cat scripts/register_github.py | head -80; grep -n "def fresh" -A80 scripts/register_github.py
Exit: 0
Output:
    298-        return
    299-    with suppress(OSError):
    300-        home = sdlc.main_root(home)
    301-    with suppress(OSError), _copy_lock(home):
    302-        kept = _load(home, REGISTER_CACHE)
    303-        # To the microsecond, so `fresh()` tells a write made since its read from the one it read.
    304-        now = datetime.now(UTC).isoformat()
    305-        wrote = {**_wrote(kept), **{str(n): now for n in numbers}}
    306-        _save(home, REGISTER_CACHE, {**kept, "wrote": wrote})
    307-
    308-
    309-def cached(home: Path) -> dict:
    310-    """What `REGISTER_CACHE` holds: `checked`, when GitHub last answered, `tried`, when it was
    311-    last asked, `why` it didn't answer then, or None, and `holders`; {} with none. `holders` is
    312-    left out unless each is shaped as the tracker's `_holder()` gives it, where the readers
    313-    subscript it, so a damaged copy is read as no copy (753)."""
    314-    kept = _load(sdlc.main_root(home), REGISTER_CACHE)
    315-    if "holders" in kept and not _whole(kept["holders"]):
    316-        del kept["holders"]
    317-    return kept

### Call 3

Command:
    grep -n "def _checked_now" -A8 scripts/sdlc.py; grep -n "def _at\b\|def _at(\|def _now\|def _whole\|def _load\|def _save" -A10 scripts/register_github.py; grep -n "\"checked\"\|\['checked'\]\|checked\b" scripts/register_github.py | head -30
Exit: 0
Stages: 0 0
Output:
    240-    the last `REGISTER_EVERY` seconds (`wrote`) is read directly and takes the listing's place,
    --
    320:def _whole(holders: object) -> bool:
    321-    """Whether `holders` is a list of holders as `_holder()` gives them, in every field a reader
    322-    takes: an int `number`, a list of names as `labels`, text or None as `body`, `title` and
    323-    `state`, and a list of comments as `comments`, each `_comment_whole()`."""
    324-    return isinstance(holders, list) and all(
    325-        isinstance(h, dict)
    326-        and isinstance(h.get("number"), int)
    327-        and isinstance(h.get("labels"), list)
    328-        and all(isinstance(n, str) for n in h["labels"])
    329-        and _texts(h, "body", "title", "state")
    330-        and isinstance(h.get("comments"), list)
    275:        _save(home, REGISTER_CACHE, {"checked": now, "tried": now, "why": None, "holders": found,
    310:    """What `REGISTER_CACHE` holds: `checked`, when GitHub last answered, `tried`, when it was
    392:    checked = _at(kept.get("checked"))
    393:    age = _age(max(0.0, _now() - checked)) if checked is not None else "an unknown time"
    902:        checked by `shows` (one of the checks above) against the listing first, then against the
    1847:    checked = _at(kept.get("checked"))
    1848:    young = checked is not None and 0 <= _now() - checked < REGISTER_EVERY

### Call 4

Command:
    grep -n "807\|two_updates\|def test_.*lock\|def test_.*each_keep\|keeps_every" tests/test_register_github.py | head -20
Exit: 0
Stages: 0 0
Output:
    3075:# ---------------------------------------------------------------- 807: the copy's updates
    3118:def test_two_updates_to_the_copy_at_once_keep_both(tmp_path, gh, monkeypatch, case) -> None:
    3119:    """807: the second update, made between the first's load and its save, is kept by the
    3145:    """807: a reading and a register write's mark update the copy while another holds the main
    3171:def test_a_lock_that_can_t_be_made_leaves_the_copy_as_today(tmp_path, gh, monkeypatch, how):
    3172:    """807: with no lock file to be had, or a lock the filesystem refuses (`ENOLCK` on NFS), the
    3195:    """807: a `'²'` key in the copy's `wrote` or the send record reads as if it weren't there."""

### Call 5

Command:
    sed -n 3060,3200p tests/test_register_github.py
Exit: 0
Output:
            def refused(fd: int) -> None:
                raise OSError(37, "No locks available")

            monkeypatch.setattr(sdlc.closing, "_lock", refused)
        rg._touched(root, 7)
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        assert cache.is_file(), "the write's mark is saved"
        assert len(rg.fresh(root)) == 3
        kept = json.loads(cache.read_text())
        assert "7" in kept["wrote"] and kept["holders"]


    @pytest.mark.parametrize("reader", ["fresh", "adopting", "ids_used"])
    def test_a_key_int_cant_read_is_no_key(tmp_path, gh, reader) -> None:
        """807: a `'²'` key in the copy's `wrote` or the send record reads as if it weren't there."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        common = sdlc.git_common_dir(root)
        (common / rg.REGISTER_CACHE).write_text(

### Call 6

Command:
    grep -n "^def _seeded\|^def _holders\|^def _repo\|^def gh\b\|^def gh(" -A25 tests/test_register_github.py | head -110
Exit: 0
Stages: 0 0
Output:
    120-    return [
    121-        _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
    122-               "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
    123-        _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
    124-               "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, bug)]),
    125-        _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
    126-               [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
    127-                entry(3, 5, NIT2)]),
    128-    ]  # fmt: skip
    129-
    130-
    131-def _edit(root: Path, text: str) -> Path:
    132-    path = Path(sdlc.main_root(root)) / sdlc.REGISTER_EDITS / "edit.md"
    133-    path.parent.mkdir(parents=True, exist_ok=True)
    134-    path.write_text(text, encoding="utf-8", newline="\n")
    135-    return path
    136-
    137-
    138-def _commit(root: Path, capsys, source: Path, **more) -> tuple[int, dict]:
    139-    capsys.readouterr()

### Call 7

Command:
    sed -n 590,625p scripts/sdlc.py; sed -n 11560,11720p scripts/sdlc.py; grep -n "_add_section(" scripts/*.py
Exit: 0
Output:
            )
        if err:
            _restore_release(rel)
            return err
        holder["prepared"] = _tail(said)
        return None


    def _note_prepared(home: Path, tag: str, holder: dict) -> None:
        """Keep what `prepare` printed on the tag, for publish to show. The tag exists by now, so a
        failure can't stop a release that a rerun would refuse: it is said, and publish shows nothing
        prepared."""
        text = holder.get("prepared") or "(no output)"
        if err := _git_err(home, "notes", "--ref", PREPARED_REF, "add", "-f", "-m", text, tag):
            holder["note_error"] = err


    def _make_tag(home: Path, made: list[str], name: str, notes: str, at: str = "HEAD") -> str | None:
        """Tag the commit `at` with a unit's notes: why not, or None. No release is left half tagged:
    scripts/sdlc.py:11592:def _add_section(rel: _Release, rel_path: str, mine: list[dict]) -> None:

### Call 8

Command:
    grep -n "_release_edits(" -B3 -A25 scripts/*.py | grep -v "^scripts/sdlc.py-115[67]" | head -80; grep -n "def _put_back" -A25 scripts/sdlc.py
Exit: 0
Output:
    11302-        return
    11303-    _git_err(home, "--literal-pathspecs", "reset", "-q", "HEAD", "--", *paths)
    11304-    listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths)
    11305-    if known := _git_paths(home, *listed):
    11306-        _git_err(home, "--literal-pathspecs", "checkout", "-q", "--", *known)
    11307-
    11308-
    11309-def _lean(records: list[dict], metrics: bool) -> list[dict]:
    11310-    """Each change as printed: without the `metrics` its `Close` commit's trailers hold, which no
    11311-    skill reads one change at a time, unless `metrics` asks for them. Only what is printed loses
    11312-    them: every aggregate is built from the full records first."""
    11313-    return records if metrics else [{k: v for k, v in r.items() if k != "metrics"} for r in records]
    11314-
    11315-
    11316-def cmd_unreleased(root: Path, metrics: bool = False) -> int:
    11317-    """The changes since the last release, as JSON, each one's measured numbers only with
    11318-    `metrics`, and with a release waiting on its pull request, `in_flight`, what `status` says of
    11319-    it: once merged and not finished, its version has no tag, which `missing` alone would have a
    11320-    person make by hand (534). Writes nothing."""
    11321-    home = main_root(root)

### Call 9

Command:
    grep -n 'report\["files"\]\|\.created\b' scripts/sdlc.py scripts/land_release.py | head -20; grep -n "changelog" tests/test_release_units.py | head -40
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:11599:        rel.created.append(rel_path)
    scripts/sdlc.py:11618:    _put_back(home, report["files"])
    scripts/sdlc.py:11619:    gone = list(rel.created)
    scripts/sdlc.py:11620:    if built and report["files"]:
    scripts/sdlc.py:11621:        out = _git_paths(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *report["files"])
    scripts/sdlc.py:11623:        gone += [f for f in report["files"] if f not in known]
    scripts/sdlc.py:11628:        left = {p for p in report["files"] if p in now}
    scripts/sdlc.py:11677:    report["files"] += [f for f in _tracked_changes(home) if f not in report["files"]]
    scripts/sdlc.py:11691:    held = {f: _read_bytes(home / f) for f in report["files"]}
    scripts/sdlc.py:11694:    others = set(_tracked_changes(home)) - before - set(report["files"])
    scripts/sdlc.py:11791:        err = _git_err(home, "--literal-pathspecs", "add", "--", *report["files"]) or _git_err(
    scripts/sdlc.py:16972:    return cmd_record(root, args.created, args.gitignore_line)
    scripts/land_release.py:253:    if files := r.report["files"]:
    scripts/land_release.py:321:    swept = [f for f in report["files"] if f in r.plan.strays and f not in r.plan.created]
    scripts/land_release.py:356:        for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
    scripts/land_release.py:533:    report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
    2:changes whose diff touches its `paths`, with its own tag, changelog section and commands.
    36:changelog = "CHANGELOG.md"
    151:    """R1: a unit's left-out `tag` and `changelog` come from `[release]`; its own `publish` is
    165:    assert reader["changelog"] == "CHANGELOG.md" and reader["publish"] is None

### Call 10

Command:
    sed -n 1,150p tests/test_release_units.py; grep -n "^def test_" tests/test_release_units.py | head -60; sed -n 520,540p scripts/land_release.py
Exit: 0
Output:
        late = f" It came with {_said_late(r)}: the command's notes list it." if r.late else ""
        return [f"{why}. Nothing was tagged and no branch moved.{late} If that commit is the release, "
                f"tag it yourself, and /sdlc:release does the rest: {tag}"]  # fmt: skip


    def _finish_release(r: _ReleasePr) -> int:
        """Tag the release GitHub has merged: bring the base branch here to the remote's, tag the merged
        commit, never another, with the approved notes, push the tag when `git.push` names release, and
        remove the branch and the record. It runs no host command, and a rerun picks up where a stop
        left it, a tag that names the merged commit taken as made."""
        entry, report, main = r.entry, r.report, r.main
        units, sha = entry["plan"], r.answer["sha"]
        report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
        report["push"] = {k: v for k, v in sdlc.closing._push_plan(main, r.cfg, "release").items()
                          if k not in ("branch", "unpushed")}  # fmt: skip
        refusals = _release_landed(r)
        notes = [_notes_of(r, u) for u in units]
        if units[0]["name"]:
            report["units"] = [{**{k: u[k] for k in ("name", "version", "next", "tag")}, "notes": n}
                               for u, n in zip(units, notes, strict=True)]  # fmt: skip

### Call 11

Command:
    sed -n 150,172p tests/test_release_units.py; sed -n 394,510p tests/test_release_units.py; grep -n '{name}' docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    # ---------------------------------------------------------------- R11: publish


    def _remote(tmp_path: Path, root: Path) -> Path:
        remote = tmp_path / "remote.git"
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(remote))
        _git(root, "remote", "add", "origin", str(remote))
        _git(root, "push", "-q", "origin", "main", "--tags")
        return remote


    def test_publish_pushes_each_unit(tmp_path: Path, capsys) -> None:
        """R11. Not `portable`: each unit's `publish` is an `echo >>` the host's `sh` runs."""
    87:tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}
    1183:`{{name}}`, `{{tier}}`, `{{stage}}`, `{{impact}}`, `{{branch}}`, `{{commit}}`, `{{depends_on}}`,
    2787:tag = "{name}/v{version}"           # every unit's, unless it names its own
    2803:`[release]`'s, and each of them may hold `{name}` beside `{version}` (and `{tag}` in a command). A
    2819:other than `{version}` and `{name}`, two units whose tags could match one another's, and

### Call 12

Command:
    grep -n '"files":' scripts/sdlc.py | sed -n 1,10p; grep -n "_put_back(home, report\[\"files\"\])" scripts/sdlc.py; grep -n '"files": ' -B2 -A2 scripts/sdlc.py | sed -n 1,40p | grep -n "changelog" 
Exit: 0
Output:
    11519:        "files": files,
    11618:    _put_back(home, report["files"])

### Call 13

Command:
    sed -n 11495,11525p scripts/sdlc.py
Exit: 0
Output:
            early += [r for r in said if pick is None]
        # Every picked unit's version files, then the changelogs, each once; the implicit unit's
        # even when refused, as before units.
        shown = picks if named else [{"unit": release_units(cfg)[0]}]
        files = list(dict.fromkeys(f for p in shown for f in p["unit"]["version_files"]))
        files += list(dict.fromkeys(p["unit"]["changelog"] for p in shown if p["unit"]["changelog"]))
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
            "next_major": next_major(home, cfg),
            "refusals": refusals,
            "done": [],
            "skipped": [],

### Call 14

Command:
    grep -n "def _make_release" -A30 scripts/land_release.py
Exit: 0
Output:
    322-    if swept:
    323-        sdlc._restore_release(r.plan)
    324-        return (f"after_bump staged {', '.join(swept)}, which was here untracked before the "
    325-                "release: commit it, ignore it or move it away, or have the command stage only its "
    326-                "own files, and release again")  # fmt: skip
    327-    commit, why = _release_commit(r)
    328-    sdlc._restore_release(r.plan, built=not why)
    329-    if why:
    330-        return why
    331-    report["done"].append("commit")
    332-    # GitHub may still merge the commit this one replaces, until the push.
    333-    kept = ("commit", "base", "subject", "plan", "approved")
    334-    was = entry.get("was")
    335-    if not begun and entry.get("pushed") and entry["pushed"] == entry["commit"]:
    336-        was = {k: entry[k] for k in kept}
    337-    units = _release_units(r.plan)
    338-    for unit, holder in zip(units, r.plan.holders, strict=True):
    339-        unit["prepared"] = holder.get("prepared")
    340-    return _save_release(
    341-        r, **begun, base=r.tip, commit=commit, pushed=r.remote_branch, subject=r.plan.subject,

### Call 15

Command:
    uv run --group dev pytest -q tests/test_release_units.py -k "changelog" 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
        def open(self, mode='r', buffering=-1, encoding=None,
                 errors=None, newline=None):
            """
            Open the file pointed to by this path and return a file object, as
            the built-in open() function does.
            """
            if "b" not in mode:
                encoding = io.text_encoding(encoding)
    >       return io.open(self, mode, buffering, encoding, errors, newline)
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-8088/test_a_changelog_that_can_t_be0/repo/units/{name}/CHANGELOG.md'

    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_release_units.py::test_a_changelog_s_name_is_the_unit_s[release]
    FAILED tests/test_release_units.py::test_a_changelog_s_name_is_the_unit_s[unit]
    FAILED tests/test_release_units.py::test_each_unit_writes_its_own_changelog
    FAILED tests/test_release_units.py::test_a_changelog_that_can_t_be_written_leaves_main_as_it_was
    4 failed, 32 deselected in 1.89s

### Call 16

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    implicit unit, `name` and `paths` None, read from today's keys, which takes every landed change
        without reading a diff."""
        rel = cfg["release"]
        if not rel["unit"]:
            return [
                {"name": None, "paths": None, "version_files": rel["version_files"],
                 **{k: rel[k] for k in UNIT_INHERITS}}
            ]  # fmt: skip
        return [
            {"name": u.get("name") or "", "paths": u.get("paths") or [],
             "version_files": u.get("version_files") or [],
             **{k: u[k] if k in u else rel[k] for k in UNIT_INHERITS}}
            for u in rel["unit"]
        ]  # fmt: skip
    '''
    new='''    implicit unit, `name` and `paths` None, read from today's keys, which takes every landed change
        without reading a diff. A named unit's `changelog` has `{name}` replaced by its name, as plain
        text, so any other brace stays as written (799)."""
        rel = cfg["release"]
        if not rel["unit"]:
            return [
                {"name": None, "paths": None, "version_files": rel["version_files"],
                 **{k: rel[k] for k in UNIT_INHERITS}}
            ]  # fmt: skip
        units = [
            {"name": u.get("name") or "", "paths": u.get("paths") or [],
             "version_files": u.get("version_files") or [],
             **{k: u[k] if k in u else rel[k] for k in UNIT_INHERITS}}
            for u in rel["unit"]
        ]  # fmt: skip
        for unit in units:
            if unit["changelog"]:
                unit["changelog"] = unit["changelog"].replace("{name}", unit["name"])
        return units
    '''
    assert old in s; s=s.replace(old,new)
    old2='''def _add_section(rel: _Release, rel_path: str, mine: list[dict]) -> None:
        """Add this release's section to one changelog. Several units naming one file each get their
        own, named `<name> <version>`, in config order from the top: each goes right after the
        marker, so the last is first."""
        shared = sum(1 for x in release_units(rel.cfg) if x["changelog"] == rel_path) > 1
        path = rel.home / rel_path
        if not path.is_file():
            rel.created.append(rel_path)
        text = path.read_bytes().decode("utf-8") if path.is_file() else "# Changelog\\n"
        today = date.today().isoformat()
        for p in reversed(mine):
            heading = f"{p['name']} {p['next']}" if shared and p["name"] else p["next"]
            text = with_changelog(text, changelog_section(rel.home, heading, p["notes"], today))
        path.write_bytes(text.encode())
    '''
    new2='''def _add_section(rel: _Release, rel_path: str, mine: list[dict]) -> str | None:
        """Add this release's section to one changelog: why it couldn't, or None. Several units naming
        one file each get their own, named `<name> <version>`, in config order from the top: each goes
        right after the marker, so the last is first. A file that can't be read or written puts the
        release's files back, as `_after_bump()` does, and a missing folder is said, never made."""
        shared = sum(1 for x in release_units(rel.cfg) if x["changelog"] == rel_path) > 1
        path = rel.home / rel_path
        try:
            if not path.is_file():
                rel.created.append(rel_path)
            text = path.read_bytes().decode("utf-8") if path.is_file() else "# Changelog\\n"
            today = date.today().isoformat()
            for p in reversed(mine):
                heading = f"{p['name']} {p['next']}" if shared and p["name"] else p["next"]
                text = with_changelog(text, changelog_section(rel.home, heading, p["notes"], today))
            path.write_bytes(text.encode())
        except (OSError, UnicodeDecodeError) as e:
            _restore_release(rel)
            return f"{rel_path} couldn't be written: {e.strerror or e}" if isinstance(
                e, OSError
            ) else f"{rel_path} couldn't be read: {e}"
        return None
    '''
    assert old2 in s; s=s.replace(old2,new2)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_release_units.py -k "changelog" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 32 deselected in 1.54s

### Call 17

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''        path.write_bytes(text.encode())
        except (OSError, UnicodeDecodeError) as e:
            _restore_release(rel)
            return f"{rel_path} couldn't be written: {e.strerror or e}" if isinstance(
                e, OSError
            ) else f"{rel_path} couldn't be read: {e}"
        return None
    '''
    new='''        path.write_bytes(text.encode())
        except OSError as e:
            why = f"{rel_path} couldn't be read or written: {e.strerror or e}"
        except UnicodeDecodeError:
            why = f"{rel_path} isn't UTF-8 text"
        else:
            return None
        _restore_release(rel)
        return why
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_release_units.py tests/test_release.py -k "changelog" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed, 141 deselected in 2.48s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_release_units.py -k "changelog_s_name or each_unit_writes" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'logs/{name}/{x}.md' == 'logs/writer/{x}.md'
    E
    E         - logs/writer/{x}.md
    E         + logs/{name}/{x}.md
    E       AssertionError: assert 'logs/{name}/{x}.md' == 'logs/writer/{x}.md'
    E
    E         - logs/writer/{x}.md
    E         + logs/{name}/{x}.md

### Call 19

Command:
    uv run --group dev pytest -q tests/test_release_units.py -k "changelog_s_name or each_unit_writes" 2>&1 | grep -E "^E  .*Assert|^FAILED|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'logs/{name}/{x}.md' == 'logs/writer/{x}.md'
    E       AssertionError: assert 'logs/{name}/{x}.md' == 'logs/writer/{x}.md'
    FAILED tests/test_release_units.py::test_a_changelog_s_name_is_the_unit_s[release]
    FAILED tests/test_release_units.py::test_a_changelog_s_name_is_the_unit_s[unit]
    FAILED tests/test_release_units.py::test_each_unit_writes_its_own_changelog
    3 failed, 33 deselected in 0.50s

### Call 20

Command:
    uv run --group dev pytest -q tests/test_release_units.py -k "each_unit_writes" 2>&1 | grep -E "^E " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/pytest-of-<user>/pytest-8093/test_each_unit_writes_its_own_0/repo/CHANGELOG-reader.md'

### Call 21

Command:
    uv run --group dev pytest -q tests/test_release_units.py -k "can_t_be_written" 2>&1 | grep -E "^E  .*Assert|^FAILED|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
                assert any(r.startswith("changelog failed: ") for r in out["refusals"]), out["refusals"]
    E           AssertionError: assert 'M reader/pkg...iter/pkg.json' == ''
    FAILED tests/test_release_units.py::test_a_changelog_that_can_t_be_written_leaves_main_as_it_was
    1 failed, 35 deselected in 0.59s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_release_units.py 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    ....................................                                     [100%]
    36 passed in 9.35s
     scripts/sdlc.py             | 43 ++++++++++++++++++++++------------
     tests/test_release_units.py | 56 +++++++++++++++++++++++++++++++++++++++++++++
     2 files changed, 85 insertions(+), 14 deletions(-)

### Call 23

Command:
    sed -n 3040,3060p tests/test_register_github.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_LAG")
        rg.fresh(root)
        before = _views(gh())
        rg.fresh(root)
        assert _views(gh()) == before
        assert "2026-12-02-1" in [e["id"] for e in sdlc.inbox_entries(root)]


    def test_a_write_made_during_a_read_stays_to_read(tmp_path, gh, monkeypatch) -> None:
        """R1: an issue written again while `fresh()` reads it stays in `wrote`, though the listing
        agreed with what that read found."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        rg._touched(root, 1)
        real = rg._tracker

        class Writing:
            def __init__(self, tracker) -> None:
                self.tracker = tracker

### Call 24

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    old='''def _update(root: Path, what: str, number: int):
        """One update to the copy: a write's mark on issue `number`, a reading, or a failed one."""
        rg = sdlc.register_github

        def run() -> None:
            if what == "touched":
                rg._touched(root, number)
            elif what == "fresh":
                rg.fresh(root)
    '''
    new='''def _update(root: Path, what: str, number: int):
        """One update to the copy: a write's mark on issue `number`, a reading, a failed one, or a
        newer one, asking GitHub once the nits' issue is gone from it."""
        rg = sdlc.register_github

        def run() -> None:
            if what == "touched":
                rg._touched(root, number)
            elif what == "fresh":
                rg.fresh(root)
            elif what == "newer fresh":
                state = root.parent / "gh.json"
                data = json.loads(state.read_text(encoding="utf-8"))
                data["issues"] = [i for i in data["issues"] if i["number"] != 3]
                state.write_text(json.dumps(data), encoding="utf-8")
                rg.fresh(root)
    '''
    assert old in s; s=s.replace(old,new)
    old='''             "touched, failed fresh", "failed fresh, touched"],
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
    '''
    new='''             "touched, failed fresh", "failed fresh, touched", "fresh, newer fresh"],
    )  # fmt: skip
    def test_two_updates_to_the_copy_at_once_keep_both(tmp_path, gh, monkeypatch, case) -> None:
        """807: the second update, made between the first's load and its save, is kept by the
        first's save: no `wrote` mark, no newer `holders` and no failure's `why` is lost. A reading's
        save is after its second load, the first having read `wrote` before GitHub. 799: a reading
        that asked GitHub later, the whole of it run after the first's listing, is kept though the
        first saves last."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        if "failed" in case:
            monkeypatch.setenv("FAKE_GH_FAIL", "list")
        first, second = case.split(", ")
        at = int(first == "fresh" and second != "newer fresh")
        threads = _second_between(monkeypatch, at, _update(root, second, 8))
    '''
    assert old in s; s=s.replace(old,new)
    old='''    if "failed fresh" in case:
            assert kept.get("why"), kept
        else:
            assert [h["number"] for h in kept.get("holders", [])] == (
                [1, 2, 3] if "fresh" in case else []
            ), kept
    '''
    new='''    if "failed fresh" in case:
            assert kept.get("why"), kept
        elif "newer" in case:
            assert [h["number"] for h in kept["holders"]] == [1, 2], kept
        else:
            assert [h["number"] for h in kept.get("holders", [])] == (
                [1, 2, 3] if "fresh" in case else []
            ), kept


    @pytest.mark.parametrize("copy", ["stamped in the future", "damaged", "stamped unreadably"])
    def test_a_copy_no_reading_could_have_left_never_blocks_a_save(
        tmp_path, gh, monkeypatch, copy
    ) -> None:
        """799: a copy saved while this reading asked GitHub is kept only when it is whole and its
        `checked` is neither in the future nor unreadable; this one is saved over."""
        rg = sdlc.register_github
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        cache = sdlc.git_common_dir(root) / rg.REGISTER_CACHE
        real = rg._tracker
        later = {
            "stamped in the future": {"checked": "2999-01-01T00:00:00+00:00", "holders": []},
            "damaged": {"checked": None, "holders": "not a list"},
            "stamped unreadably": {"checked": "soon", "holders": []},
        }[copy]

        class Saving:
            def __init__(self, tracker) -> None:
                self.tracker = tracker

            def __getattr__(self, name):
                return getattr(self.tracker, name)

            def holders(self, labels):
                found = self.tracker.holders(labels)
                stamp = later["checked"] or datetime.now(UTC).isoformat()
                cache.write_text(json.dumps({**later, "checked": stamp}), encoding="utf-8")
                return found

        monkeypatch.setattr(rg, "_tracker", lambda home: Saving(real(home)))
        rg.fresh(root)
        kept = json.loads(cache.read_text(encoding="utf-8"))
        assert [h["number"] for h in kept["holders"]] == [1, 2, 3], kept
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "^from datetime\|^import datetime\|UTC" tests/test_register_github.py | head -3
Exit: 0
Stages: 0 0
Output:
    3182:            stamp = later["checked"] or datetime.now(UTC).isoformat()

### Call 25

Command:
    sed -n 1,40p tests/test_register_github.py | grep -n "^import\|^from"
Exit: 0
Stages: 0 0
Output:
    9:from __future__ import annotations
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:import threading
    16:from pathlib import Path
    18:import pytest

### Call 26

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'
    s=open(p).read()
    s=s.replace("import threading\nfrom pathlib import Path\n","import threading\nfrom datetime import UTC, datetime\nfrom pathlib import Path\n",1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or never_blocks" 2>&1 | grep -E "^E  .*Assert|^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
                     "touched, failed fresh", "failed fresh, touched", "fresh, newer fresh"],
            if "failed" in case:
            if "failed fresh" in case:
    E           AssertionError: {'checked': '2027-01-01T00:01:26+00:00', 'tried': '2027-01-01T00:01:26+00:00', 'why': None, 'holders': [{'number': 1, ...tle', ...}, {'number': 3, 'url': 'https://github.com/o/r/issues/3', 'state': 'OPEN', 'title
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[fresh, newer fresh]
    1 failed, 8 passed, 197 deselected in 3.16s

### Call 27

Command:
    python3 - <<'EOF'
    p='scripts/register_github.py'
    s=open(p).read()
    old='''    since the listing lags a write (783); one that can't be read keeps the listing's. One the
        listing shows as read (open and alike, or closed and absent) leaves `wrote` unless written
        again since, so it is read no more."""
        home = sdlc.main_root(home)
        try:
    '''
    new='''    since the listing lags a write (783); one that can't be read keeps the listing's. One the
        listing shows as read (open and alike, or closed and absent) leaves `wrote` unless written
        again since, so it is read no more. Its `checked` is when it began asking GitHub, and a whole
        copy another reading saved meanwhile, begun later, is left as it is (799, `_newer()`); the
        caller still gets this reading."""
        home = sdlc.main_root(home)
        # To the microsecond, so two readings begun in one second are told apart.
        began = datetime.now(UTC).isoformat()
        try:
    '''
    assert old in s; s=s.replace(old,new)
    old='''    found = [listed[n] for n in sorted(listed)]
        now = sdlc._checked_now()
        with suppress(OSError), _copy_lock(home):
            wrote = _wrote(_load(home, REGISTER_CACHE))
            # R1: an issue the listing shows as read is read no more, unless written again since.
            wrote = {n: at for n, at in wrote.items() if agreed.get(n) != at}
            _save(home, REGISTER_CACHE, {"checked": now, "tried": now, "why": None, "holders": found,
                                         "wrote": wrote})  # fmt: skip
        return found
    '''
    new='''    found = [listed[n] for n in sorted(listed)]
        with suppress(OSError), _copy_lock(home):
            kept = _load(home, REGISTER_CACHE)
            if _newer(kept, began):
                return found
            wrote = _wrote(kept)
            # R1: an issue the listing shows as read is read no more, unless written again since.
            wrote = {n: at for n, at in wrote.items() if agreed.get(n) != at}
            _save(home, REGISTER_CACHE, {"checked": began, "tried": began, "why": None,
                                         "holders": found, "wrote": wrote})  # fmt: skip
        return found


    def _newer(kept: dict, began: str) -> bool:
        """Whether `kept`, the copy as loaded, holds a reading begun after `began`: whole, and its
        `checked` later than `began` and not in the future. A copy missing, damaged or stamped in
        the future is not, so it never blocks a save."""
        checked, start = _at(kept.get("checked")), _at(began)
        return (
            _whole(kept.get("holders"))
            and checked is not None
            and start is not None
            and start < checked <= _now()
        )
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 69%]
    ..............................................................           [100%]
    206 passed in 196.12s (0:03:16)

### Call 28

Command:
    grep -rn "strptime" scripts/ plugins/factory/scripts/ | head; grep -rn "cached(\|REGISTER_CACHE" scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/register_github.py" | head
Exit: 0
Stages: 0 0 0
Output:
    scripts/board.py:329:        return datetime.strptime(opened, sdlc.OPENED_FORMAT).replace(tzinfo=UTC).timestamp(), (
    scripts/board.py:1049:    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()
    scripts/run_records.py:479:        return datetime.strptime(stamp, STAMP_FORMAT).replace(tzinfo=UTC)
    scripts/run_records.py:689:    since = datetime.strptime(rec["since"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    scripts/run_records.py:3331:        return datetime.strptime(value, RUN_TIME_FORMAT).replace(tzinfo=UTC)
    scripts/run_records.py:4841:        datetime.strptime(value, AUTOPILOT_TIME)
    scripts/sdlc.py:3509:        return datetime.strptime(value, OPENED_FORMAT).replace(tzinfo=UTC)
    scripts/sdlc.py:8776:        seconds = (datetime.strptime(now, fmt) - datetime.strptime(since, fmt)).total_seconds()
    scripts/sdlc.py:9430:        at = datetime.strptime(since, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()
    scripts/sdlc.py:9498:        at = datetime.strptime(rounds[-1]["at"], SHIP_STAMP).replace(tzinfo=UTC).timestamp()
    scripts/sdlc.py:12665:    `REGISTER_CACHE`: what it moves, where, the config's diff, the question and the key its yes

### Call 29

Command:
    grep -rn '\["checked"\]\|get("checked")' scripts/*.py | grep -iv "ci\b" | head
Exit: 0
Stages: 0 0 0
Output:
    scripts/ci_reading.py:63:        checked = datetime.fromisoformat(data["checked"]).timestamp()
    scripts/pr_reading.py:122:            and (at := _at(h.get("checked"))) is not None
    scripts/pr_reading.py:126:            out[name] = max(found, key=lambda h: _at(h["checked"]))
    scripts/pr_reading.py:135:    at = {name: _at(usable[name]["checked"]) if name in usable else 0 for name in entries}
    scripts/pr_reading.py:194:    return None if closes is not None and _at(held["checked"]) < closes else held["reading"]
    scripts/register_github.py:290:    checked, start = _at(kept.get("checked")), _at(began)
    scripts/register_github.py:411:    checked = _at(kept.get("checked"))
    scripts/register_github.py:1866:    checked = _at(kept.get("checked"))
    scripts/updates.py:123:        checked = datetime.fromisoformat(data["checked"]).timestamp()
    scripts/updates.py:212:    report |= {"latest": data["latest"], "checked": data["checked"], "installs": installs}

### Call 30

Command:
    sed -n 250,292p scripts/register_github.py
Exit: 0
Output:
        found = [listed[n] for n in sorted(listed)]
        with suppress(OSError), _copy_lock(home):
            kept = _load(home, REGISTER_CACHE)
            if _newer(kept, began):
                return found
            wrote = _wrote(kept)
            # R1: an issue the listing shows as read is read no more, unless written again since.
            wrote = {n: at for n, at in wrote.items() if agreed.get(n) != at}
            _save(home, REGISTER_CACHE, {"checked": began, "tried": began, "why": None,
                                         "holders": found, "wrote": wrote})  # fmt: skip
        return found


    def _newer(kept: dict, began: str) -> bool:
        """Whether `kept`, the copy as loaded, holds a reading begun after `began`: whole, and its
        `checked` later than `began` and not in the future. A copy missing, damaged or stamped in
        the future is not, so it never blocks a save."""
        checked, start = _at(kept.get("checked")), _at(began)
        return (
            _whole(kept.get("holders"))

### Call 31

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "newer" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
                     "touched, failed fresh", "failed fresh, touched", "fresh, newer fresh"],
            if "failed" in case:
            if "failed fresh" in case:

### Call 32

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "newer" 2>&1 | grep -E "^E |FAILED|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
                     "touched, failed fresh", "failed fresh, touched", "fresh, newer fresh"],
            if "failed" in case:
            if "failed fresh" in case:
    E           AssertionError: {'checked': '2027-01-01T00:05:23.216711+00:00', 'tried': '2027-01-01T00:05:23.216711+00:00', 'why': None, 'holders': [...tle', ...}, {'number': 3, 'url': 'https://github.com/o/r/issues/3', 'state': 'OPEN', 'title

### Call 33

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "newer" 2>&1 | grep -E "^E  +Assert|^FAILED" | cut -c1-120
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'checked': '2027-01-01T00:05:30.890830+00:00', 'tried': '2027-01-01T00:05:30.890830+00:00',
    FAILED tests/test_register_github.py::test_two_updates_to_the_copy_at_once_keep_both[fresh, newer fresh]

### Call 34

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "never_blocks" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-120
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'checked': '2999-01-01T00:00:00+00:00', 'holders': []}
    FAILED tests/test_register_github.py::test_a_copy_no_reading_could_have_left_never_blocks_a_save[stamped in the future]
    1 failed, 2 passed, 203 deselected in 0.23s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "never_blocks" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-120
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_register_github.py::test_a_copy_no_reading_could_have_left_never_blocks_a_save[damaged]
    1 failed, 2 passed, 203 deselected in 0.22s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "never_blocks and damaged" 2>&1 | grep -E "^E " | cut -c1-140 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       TypeError: string indices must be integers, not 'str'

### Call 37

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "never_blocks and damaged" 2>&1 | grep -E "^E " | cut -c1-140 | head -3
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'checked': '2027-01-01T00:05:57.199694+00:00', 'holders': 'not a list'}
    E       assert False
    E        +  where False = isinstance('not a list', list)

### Call 38

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "never_blocks" 2>&1 | grep -E "^E  +Assert|^FAILED|passed|failed" | cut -c1-140
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'checked': 'soon', 'holders': []}
    FAILED tests/test_register_github.py::test_a_copy_no_reading_could_have_left_never_blocks_a_save[stamped unreadably]
    1 failed, 2 passed, 203 deselected in 0.21s

### Call 39

Command:
    git diff scripts/register_github.py | head -80; uv run --group dev pytest -q tests/test_register_github.py -k "two_updates or never_blocks or a_lock or waits_on" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
         return found


    +def _newer(kept: dict, began: str) -> bool:
    +    """Whether `kept`, the copy as loaded, holds a reading begun after `began`: whole, and its
    +    `checked` later than `began` and not in the future. A copy missing, damaged or stamped in
    +    the future is not, so it never blocks a save."""
    +    checked, start = _at(kept.get("checked")), _at(began)
    +    return (
    +        _whole(kept.get("holders"))
    +        and checked is not None
    +        and start is not None
    +        and start < checked <= _now()
    +    )
    +
    +
     def _wrote(kept: dict) -> dict[str, str]:
         """A copy's `wrote`: each issue number a register write touched, as text, with when, kept
         only while younger than `REGISTER_EVERY` seconds; {} for none, or a damaged one."""
    12 passed, 194 deselected in 3.11s

### Call 40

Command:
    python3 - <<'EOF'
    p='scripts/register_github.py'
    s=open(p).read()
    old='''    checked, start = _at(kept.get("checked")), _at(began)
        return (
            _whole(kept.get("holders"))
            and checked is not None
            and start is not None
            and start < checked <= _now()
        )
    '''
    new='''    checked = _at(kept.get("checked"))
        return _whole(kept.get("holders")) and checked is not None and _at(began) < checked <= _now()
    '''
    assert old in s; s=s.replace(old,new)
    old='''  it (807, `_copy_lock()`), never around a call to GitHub, so two at once
      each keep the other's.'''
    assert old not in s
    old='''at once, until the listing shows it as read. Each update to the copy loads, changes and saves
      it under `REGISTER_LOCK` (807, `_copy_lock()`), never around a call to GitHub, so two at once
      each keep the other's.
    '''
    new='''at once, until the listing shows it as read. Each update to the copy loads, changes and saves
      it under `REGISTER_LOCK` (807, `_copy_lock()`), never around a call to GitHub, so two at once
      each keep the other's, and of two readings the copy keeps the one that asked GitHub later,
      whichever saves last (799, `_newer()`).
    '''
    assert old in s, "doc"; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check scripts/ tests/test_register_github.py tests/test_release_units.py && uv run --group dev ruff format --check scripts/ tests/ | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    263 files already formatted
    [This command modified 1 file you've previously read: scripts/register_github.py. Call Read before editing.]

### Call 41

Command:
    sed -n 2780,2825p docs/REFERENCE.md; git grep -n "sdlc-register.json\|REGISTER_CACHE\|two readings\|register's copy" -- docs README.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    `releases nothing:`, where it blocks nothing. `/sdlc:release` releases every unit with something
    to release in one commit, `Release reader 1.3.0, writer 0.4.1`, with one tag each, behind its one
    question, and `/sdlc:release <unit>` (`release --unit <name>`) releases one alone. `--version`
    needs a unit. A unit held by its own problem (a bad `impact:` among its changes, its tag missing)
    is named, and the others still release. In a changelog two units share, each unit's section is
    headed `<name> <version>`, in config order. `/sdlc:publish` pushes each unit's current tag and runs
    each unit's `publish`. A tag the remote lacks may have only `Release …` commits after it, another
    unit's release (with `[git] land = "pr"`, landed work may follow it too: *Through a pull request*,
    below). `config` warns of a unit with no `name` or one used twice, no `paths` or
    `version_files`, a version file two units name, a `tag` without `{version}` or with a placeholder
    other than `{version}` and `{name}`, two units whose tags could match one another's, and
    `release.version_files` set beside units, and `release` and `publish` refuse until it is fixed.
    Without `[[release.unit]]`, the repo is one unit read from the keys above, as it always was.

    **Shims: `release.deprecations`.** A shim is code kept working for something older: an old key
    still read, an old name still accepted. Each one the repo keeps is a `[[shim]]` in
    `.sdlc/deprecations.toml`, with the release that drops it:
    docs/CONTRIBUTING.md:583:| `scripts/register_github.py` | the register kept as GitHub issues (558), the second backend of `register_of()`, chosen where the base branch sets `[register] backend = "issues"` with the GitHub tracker: each entry
    docs/REFERENCE.md:1648:A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers
    docs/REFERENCE.md:4135:arch, so two readings of one machine agree and the class says no more than the line does. It

### Call 42

Command:
    sed -n 1640,1665p docs/REFERENCE.md
Exit: 0
Output:
    id and `next-entry` never gives it again; a rerun on a clone without the record finds the entry by
    its text.
    A reading is cached in `sdlc-register.json` there too: `status`, `entries` and the other readers
    that only show read GitHub again at most every five minutes, and the board never asks, showing the
    copy as `status` last read it. An entry just written shows at once all the same: for five minutes
    after a write, each reading reads the issues it touched directly, past a listing that lags, until
    the listing shows each as it read; an issue that can't be read keeps what the listing said. Two
    sessions updating the copy at once each keep the other's, under `sdlc-register.lock` beside it,
    held only while the copy is saved, never while GitHub is asked. Offline,
    `status` says how old the copy it shows is and why GitHub couldn't be reached, a write refuses,
    writing nothing, and `next-entry` gives no id. The issues filed this way are the register's, never
    intake's: triage passes over every one. When the base branch's `.sdlc/work/inbox.md` still holds
    entries, `status` and `vet` say how many and the way on, a move: set `backend` back to `"file"`
    there, then run `/sdlc:setup register`. They are never read as the register.

    **Moving a register to GitHub issues: `/sdlc:setup register`.** A repo whose register is the file
    moves it with one yes. The question's preview names the repo the issues go on and lists every
    entry, where it goes and what is done with it, and says that each entry's text becomes a comment
    there, readable by anyone who can see the repo. `sdlc.py register --to github` then files every
    entry under its own id, so no `After:`, `Groups:`, `idea:`, `fixes:` or `entries.md` line changes,

### Call 43

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''held only while the copy is saved, never while GitHub is asked. Offline,'''
    new='''held only while the copy is saved, never while GitHub is asked, and of two readings the copy keeps
    the one that asked GitHub later, whichever saves last. Offline,'''
    assert old in s; s=s.replace(old,new)
    old='''headed `<name> <version>`, in config order. `/sdlc:publish`'''
    new='''headed `<name> <version>`, in config order; a `changelog` holding `{name}`, such as
    `CHANGELOG-{name}.md`, is each unit's own file. A changelog that can't be written, one in a folder
    that isn't there, fails the release with the reason and puts every file back. `/sdlc:publish`'''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    git grep -n "changelog" -- README.md docs/*.md | grep -i "{name}\|unit" | head
Exit: 0
Stages: 0 0 0
Output:
    docs/FEATURES.md:114:- **`release units`**: `[[release.unit]]`, the parts of a repo released apart, each on its own version, tag and changelog section, from the landed changes whose diff touches its paths. Specified: `docs/REFERENCE.md`. De
    docs/REFERENCE.md:87:tag = "{name}/v{version}"                   # optional: else [release]'s; changelog, after_bump, prepare and publish too, each with {name}
    docs/REFERENCE.md:2803:A unit that leaves out `tag`, `changelog`, `after_bump`, `prepare` or `publish` takes
    docs/REFERENCE.md:2808:Each unit then has its own boundary (its newest tag), bump, due rule and changelog section.
    docs/REFERENCE.md:2814:is named, and the others still release. In a changelog two units share, each unit's section is
    docs/REFERENCE.md:2815:headed `<name> <version>`, in config order; a `changelog` holding `{name}`, such as
    docs/REFERENCE.md:2816:`CHANGELOG-{name}.md`, is each unit's own file. A changelog that can't be written, one in a folder

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 799 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/799-unit-changelogs-and-newer-register-reading/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wha

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 45

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 799 2>&1 | grep -E "passed|failed|error|green|red|already" | head
Exit: 0
Stages: 0 0 0
Output:
    799-unit-changelogs-and-newer-register-reading: this code already passed an earlier check (2027-01-01T00:13:14Z), which the round's snapshot takes as its gate; nothing ran

### Call 46

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/register_github.py
     M scripts/sdlc.py
     M tests/test_register_github.py
     M tests/test_release_units.py
    ?? .sdlc/work/
     docs/REFERENCE.md             |  7 ++++--
     scripts/register_github.py    | 27 +++++++++++++++-----
     scripts/sdlc.py               | 43 +++++++++++++++++++++-----------
     tests/test_register_github.py | 58 ++++++++++++++++++++++++++++++++++++++++---
     tests/test_release_units.py   | 56 +++++++++++++++++++++++++++++++++++++++++
     5 files changed, 165 insertions(+), 26 deletions(-)

