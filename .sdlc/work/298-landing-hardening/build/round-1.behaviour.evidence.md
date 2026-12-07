# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b6d33c63-92e2-4d25-8690-7c7aa33d4309
Task: review

### Call 1

Command:
    ls -R .sdlc/work/298-landing-hardening && git log --oneline -5 && git status --short && git merge-base HEAD main && git diff main...HEAD --stat
Exit: 0
Output:
    reviewer-test.sessions
    spec-draft.md
    spec-writer.sessions
    step.md
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/
    6b28d3baa4fcf95c245a0fb683b8d16617ab87b5

### Call 2

Command:
    git diff
Exit: 0
Output:
    +vouched answered
     and directed round records (`build/round-<N>.answered.md`, `build/round-<N>.directed.md`), and the
     clock only for a park (`now`, which its caller may give): a host's check exiting the base branch's
     `[park] exit` parks the change on the resource it names until a retry,
    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 2e7aad03..d4653204 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -545,9 +545,17 @@ round.
                                     record is, removed by the next attempt that isn't busy
       runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; written
                                     by hold, read by status and the board at plan or design
    -  runs/edited.md                EDITED: decisions.md or spec.md, then BY: the role, task and
    -                                session, WAS: its hash before and COPY: the copy of it as it was,
    -                                runs/<name>.<session>.before, offered only while it still holds
    +  build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
    +                                opened round land-<n>, so the fix's own new files are told from
    +                                strays; read only while the records ledger vouches for it
    ...
    </persisted-output>

### Call 3

Command:
    git diff -- plugins/factory/scripts
Exit: 0
Output:
    +    stray = _stray([*records, *moved], entries)
         allowed = {*replayed, *files, *moved, *records}
         stray = list(dict.fromkeys([*stray, *(p for p in staged if p not in allowed)]))
         # A moved file the resolution changed, staged or not: its text is neither side's.
         carried = [p for p in moved if _neither_side(root, p)]
         if stray:
    -        backups = _sed_backups(root, stray, [*files, *moved])
    +        backups = _sed_backups(stray, [*files, *moved], entries)
             edited = [p for p in stray if p not in backups]
             whys, plains = [], []
             if edited:
    @@ -3673,7 +3717,7 @@ def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) ->
                 whys.append(f"left a sed backup of its conflicted files: {listed}")
                 plains.append(
                     f"the resolution left {listed}, the backup an in-place sed writes beside the "
    -                f"file it edits: delete it in its worktree (rm -- {' '.join(backups)})"
    +                f"file it edits: delete it in its worktree (rm -- {shlex.join(backups)})"
                 )
             why = "; ".join(whys)
             plain = "; ".join(plains) + (

### Call 4

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py -k "recover or untracked or unrecorded or rewrote or failed_record or sed_backup or conflict_stages or symlink or status_once or plain_line or read_only_command or stack_conflict or replay"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 67%]
    ...................................                                      [100%]
    107 passed in 281.51s (0:04:41)

### Call 5

Command:
    mkdir -p /tmp/behaviour-298 && cat > /tmp/behaviour-298/note.py <<'EOF'
    import importlib.util, subprocess, sys, tempfile
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("factory", Path(sys.argv[1]).resolve())
    f = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = f
    spec.loader.exec_module(f)
    ev = f.evidence

    root = Path(tempfile.mkdtemp())
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    folder = root / ".sdlc" / "work" / "001-x"
    (folder / "build").mkdir(parents=True)
    one, two = folder / "build" / "round-1.md", folder / "build" / "round-2.md"
    note = folder / ev.UNRECORDED

    ev._note_unrecorded(root, folder, one, "disk full")
    print("written by script:", repr(note.read_text()), "->", ev.unrecorded(root, folder, one))
    note.write_text("", encoding="utf-8")
    note.write_text("junk\n", encoding="utf-8")
    print("line deleted by hand ->", ev.unrecorded(root, folder, one))
    ev._note_unrecorded(root, folder, two, None)
    print("after another reply's run is recorded:", repr(note.read_text()),
          "vouched", f.vouched(root, folder, note), "->", ev.unrecorded(root, folder, one))
    EOF
    cd <path-to-clone>/.claude/worktrees/298-landing-hardening && uv run --group dev python /tmp/behaviour-298/note.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    written by script: 'build/round-1.md: disk full\n' -> disk full
    line deleted by hand -> runs/unrecorded isn't a record the script wrote: remove it, then rerun
    after another reply's run is recorded: 'junk\n' vouched True -> None

### Call 6

Command:
    grep -n "_note_unrecorded\|factory._vouch(root, folder, path, text)" plugins/factory/scripts/evidence.py; ls .sdlc/work/298-landing-hardening/checks.md .sdlc/work/298-landing-hardening/decisions.md; git status --short
Exit: 0
Output:
    101:# (`_note_unrecorded()`). Its run's calls are in no record, so the reply is a stop (280). Each
    182:    why there is none, never raising. Either way `UNRECORDED` is told (`_note_unrecorded()`)."""
    190:            _note_unrecorded(root, folder, target, None)
    192:    _note_unrecorded(root, folder, target, problem)
    196:def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
    213:                factory._vouch(root, folder, path, text)
    711:    factory._vouch(root, folder, path, text)
    ls: .sdlc/work/298-landing-hardening/checks.md: No such file or directory
    ls: .sdlc/work/298-landing-hardening/decisions.md: No such file or directory
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/

### Call 7

Command:
    uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......................s................................................. [ 68%]
    .................................                                        [100%]
    104 passed, 1 skipped, 261 deselected in 14.48s

## Run 2

Session: 0db23994-f8db-4f94-bb8a-78d300ae9367
Task: mend

### Call 1

Command:
    ls .sdlc/work/298-landing-hardening .sdlc/work/298-landing-hardening/build .sdlc/work/298-landing-hardening/reviews/round-1 /tmp/behaviour-298; git status --short; git log --oneline -8
Exit: 0
Output:
    /tmp/behaviour-298:
    note.py
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28

### Call 2

Command:
    ls .sdlc/work/298-landing-hardening/checks.md .sdlc/work/298-landing-hardening/decisions.md; cat .sdlc/work/298-landing-hardening/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/298-landing-hardening/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    uv run --group dev python /tmp/behaviour-298/note.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    written by script: 'build/round-1.md: disk full\n' -> disk full
    line deleted by hand -> runs/unrecorded isn't a record the script wrote: remove it, then rerun
    after another reply's run is recorded: 'junk\n' vouched True -> None

### Call 4

Command:
    uv run --group dev pytest -q -m portable tests/test_land.py tests/test_train.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......................s................................................. [ 68%]
    .................................                                        [100%]
    104 passed, 1 skipped, 261 deselected in 58.43s

### Call 5

Command:
    uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py tests/test_evidence_record.py tests/test_factory_edits.py -k "recover or untracked or unrecorded or rewrote or failed_record or sed_backup or conflict_stages or symlink or status_once or plain_line or read_only_command or stack_conflict or replay"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 67%]
    ...................................                                      [100%]
    107 passed in 138.05s (0:02:18)

### Call 6

Command:
    git diff -- plugins/factory/scripts/evidence.py; git status --short
Exit: 0
Output:
     def evidence_record(folder: Path, target: Path) -> Path | None:
    @@ -606,7 +628,7 @@ def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[
         text = reply.read_text(encoding="utf-8")
         record = evidence_record(folder, reply)
         unchecked = "no command it cites can be checked"
    -    if (why := unrecorded(folder, reply)) is not None:
    +    if (why := unrecorded(root, folder, reply)) is not None:
             return [f"{where}: its session's {EVIDENCE_NO_RECORD} wasn't written ({why}): {unchecked}"]
         named = f", {record.relative_to(folder).as_posix()}" if record else ""
         if record is None or not record.is_file():
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_evidence_record.py
     M tests/test_factory_edits.py
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/298-landing-hardening/

### Call 7

Command:
    grep -n "factory._vouch(root, folder, path, text)" plugins/factory/scripts/evidence.py
Exit: 0
Output:
    213:                factory._vouch(root, folder, path, text)
    711:    factory._vouch(root, folder, path, text)

