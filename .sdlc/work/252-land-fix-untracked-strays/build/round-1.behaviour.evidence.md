# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2144de24-e19c-41d5-a4d9-6fde23b1d576
Task: review

### Call 1

Command:
    ls .sdlc/work/252-land-fix-untracked-strays .sdlc/work/252-land-fix-untracked-strays/build; cat .sdlc/work/252-land-fix-untracked-strays/intent.md; cat .sdlc/work/252-land-fix-untracked-strays/build/round-1.gate.md | head -30; git status --short; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
    ?? .sdlc/work/252-land-fix-untracked-strays/

### Call 2

Command:
    git diff; grep -n "untracked\|stray" tests/test_land.py | head -30
Exit: 0
Output:
    1279:    tree = _ready(root, "strayed", "strayed's one")
    1285:    (tree / "stray.txt").write_text("not the landing's\n", encoding="utf-8")
    1294:    assert code == 1 and "stray.txt" in out["refusals"][0], out
    1297:    assert code == 1 and "stray.txt" in out["refusals"][0], out
    2945:    # 246: a file added by hand is staged first; an untracked one the landing refuses as a stray.
    3082:def test_a_fix_amends_the_builders_new_files_and_refuses_a_stray(
    3085:    """252: `--ask` lists the untracked files outside the change's folder; `--commit` amends a
    3087:    and amends nothing while it stays. With no list, any untracked file outside is refused."""
    3089:    tree = _ready(root, "strays", "strays' one")
    3093:    (tree / "stray.txt").write_text("a gate run's leftover\n", encoding="utf-8")
    3096:    listed = folder / "build" / "land-1.untracked"
    3097:    assert listed.read_text(encoding="utf-8").splitlines() == ["stray.txt"]
    3100:        (tree / "README.md").write_text("strays' one\nTWO\nthree\n", encoding="utf-8")
    3112:    assert "stray.txt" in said and "new.txt" not in said and "git add" in said, out
    3115:    listed.unlink()  # a round opened before the list: every untracked file is a stray
    3119:    assert "stray.txt" in said and "new.txt" in said, out
    3122:    listed.write_text("stray.txt\n", encoding="utf-8", newline="\n")
    3123:    (tree / "stray.txt").unlink()
    3363:        "uncommitted outside the change's folder: stray.txt, other.txt",
    3372:    assert "stray.txt, other.txt" in factory.landing._amend_plain(raws[1], "012"), (

### Call 3

Command:
    uv run --group dev pytest tests/test_land.py -q -k "fix" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 102 deselected in 63.50s (0:01:03)

## Run 2

Session: 37b19655-1c74-4161-8ed9-9c0f1101ae2a
Task: mend

### Call 1

Command:
    cat .sdlc/work/252-land-fix-untracked-strays/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/252-land-fix-untracked-strays/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/252-land-fix-untracked-strays; git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || echo HEAD~1) HEAD
Exit: 0
Output:
    build
    intent.md
    notes.md
    reviews
    runs
     .sdlc/work/inbox.md | 7 +++++++
     1 file changed, 7 insertions(+)

### Call 3

Command:
    git log --oneline -5; git status --short | head -20; grep -n "land_fix\|untracked" plugins/factory/scripts/landing.py | head -60
Exit: 0
Output:
    1599:    """Each entry `git status --porcelain -z --untracked-files=all` prints for `root`, as its
    1605:            ["git", "-C", str(root), "status", "--porcelain", "-z", "--untracked-files=all"],
    1623:    """Every path `root` has uncommitted, untracked ones included (`_status_entries()`). None
    1636:    an entry that isn't unmerged whose worktree column isn't blank, or an untracked one (`??`). A
    1695:    names: a fix the builder made at landing (`cmd_land_fix()`), staged with the record."""
    1865:def cmd_land_fix(root: Path, ident: str, ask: str | None, commit: bool) -> int:
    1873:    the new `HEAD` is gated again before its review: every tracked path, and each untracked one
    1874:    `--ask` didn't list in `build/land-<round>.untracked` (`_untracked_outside()`, written once).
    1875:    An untracked path it listed, or any with no list, is a stray, not the builder's: refused,
    1894:        new = _untracked_outside(entries, folder, root)
    1895:        before = _fix_untracked_path(folder, n)
    1898:            why = "untracked outside the change's folder, not written by the fix: " + ", ".join(
    1936:    # What was untracked before the builder ran, so `--commit` tells its new files from strays;
    1938:    if not (listed := _fix_untracked_path(folder, k)).is_file():
    1939:        found = "".join(f"{p}\n" for p in _untracked_outside(entries, folder, root))
    1945:def _fix_untracked_path(folder: Path, n: int) -> Path:
    1946:    """Where `land-fix --ask` lists the untracked paths outside change `folder` as landing round
    1948:    return folder / "build" / f"land-{n}.untracked"
    1951:def _untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:
    1952:    """The untracked paths in `_status_entries()`'s `entries` for worktree `root` outside change

### Call 4

Command:
    git diff -U2 plugins/factory/scripts/landing.py | head -150; git diff --stat; uv run --group dev pytest tests/test_land.py -q -k "land_fix or untracked" 2>&1 | tail -15
Exit: 0
Output:
    +    return folder / "build" / f"land-{n}.untracked"
    +
    +
    +def _untracked_outside(entries: list[tuple[str, str]], folder: Path, root: Path) -> list[str]:
    +    """The untracked paths in `_status_entries()`'s `entries` for worktree `root` outside change
    +    `folder` and `STATE_FILES`: the files a fix at landing must tell apart, the builder's own new
    +    ones from strays (252)."""
    +    own = folder.relative_to(root).as_posix() + "/"
    +    state = {f".sdlc/{name}" for name in STATE_FILES}
    +    return [p for xy, p in entries if xy == "??" and not p.startswith(own) and p not in state]
    +
    +
     def _not_already_made(root: Path, folder: Path, n: int) -> list[str]:
         """Why an empty fix in landing round `n` can't go on: no builder's report, no
     plugins/factory/scripts/landing.py | 49 ++++++++++++++++++++++++++++++++++---
     tests/test_land.py                 | 50 ++++++++++++++++++++++++++++++++++++++
     2 files changed, 95 insertions(+), 4 deletions(-)
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 109 deselected in 2.36s

### Call 5

Command:
    git diff tests/test_land.py | grep "^+def\|^+@"; uv run --group dev pytest tests/test_land.py -q -k "stray or fix" 2>&1 | tail -8
Exit: 0
Output:
    +@needs_uv
    +def test_a_fix_amends_the_builders_new_files_and_refuses_a_stray(
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .........                                                                [100%]
    9 passed, 101 deselected in 51.22s

