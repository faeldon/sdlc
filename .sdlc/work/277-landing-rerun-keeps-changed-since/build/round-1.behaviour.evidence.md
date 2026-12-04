# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a9538fc-1d47-4a0b-8884-b9baf7b6e115
Task: review

### Call 1

Command:
    cd .sdlc/work/277-landing-rerun-keeps-changed-since && cat intent.md; ls . build; cat build/round-1.gate.md | head -20; ls checks.md decisions.md 2>&1; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    Seconds: 409.6
    Waited: 31.9
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    ls: checks.md: No such file or directory
    ls: decisions.md: No such file or directory
    3a0763a File 2026-12-04-59, 2026-12-04-60
    485df65 Close 268-train-retries-index-lock
    15be73a A landing train waits out git's lock instead of calling it a refusal
     plugins/factory/scripts/landing.py | 10 +++++++---
     tests/test_land.py                 | 28 ++++++++++++++++++++++++++++
     2 files changed, 35 insertions(+), 3 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/277-landing-rerun-keeps-changed-since && git diff $(git merge-base HEAD main) -- plugins tests
Exit: 0
Output:
    +    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    +    _hook(root, "hook says no")
    +    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    +    assert code == 1 and "hook says no" in out["refusals"][0], out
    +    assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
    +    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    +    said = "changed since its last review: README.md"
    +    assert said in batch["batch"][0]["signals"], batch
    +    _hook(root, None)
    +    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    +    assert (code, out["state"]) == (0, "committed"), out
    +    body = _git(tree, "log", "-1", "--format=%B")
    +    assert "Changed since its last review: README.md\n" in body, body
    +    assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 1}
    +    assert factory.landing._unreviewed_at_test(tree, folder, cfg) == [], "landed: nothing read"
    +
    +
     # ---------------------------------------------------------------- a fix asked at landing (104)

     FIX_WORDS = "keep the second line as TWO"

### Call 3

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q -p no:cacheprovider 2>&1 | tail -8; grep -n "def _commit_failed" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 16.25s
    1621:def _commit_failed(root: Path, folder: Path) -> bool:
    1622-    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    1623-    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    1624-    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    1625-    if f"\n{factory.LANDED}: " in "\n" + (factory._git(root, "log", "-1", "--format=%B") or ""):
    1626-        return False
    1627-    rel = (folder / "intent.md").relative_to(root).as_posix()
    1628-    return (
    1629-        factory.frontmatter(factory._git(root, "show", f"HEAD:{rel}") or "").get("stage")
    1630-        != "shipped"
    1631-    )
    1632-
    1633-

## Run 2

Session: d9c24e52-1381-41f6-9935-2ee026f24d85
Task: mend

### Call 1

Command:
    cat .sdlc/work/277-landing-rerun-keeps-changed-since/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/277-landing-rerun-keeps-changed-since/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    ls .sdlc/work/277-landing-rerun-keeps-changed-since; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
    build
    intent.md
    reviews
    runs
     .sdlc/work/inbox.md                | 16 ++++++++++++++++
     plugins/factory/scripts/landing.py | 10 +++++++---
     tests/test_land.py                 | 28 ++++++++++++++++++++++++++++
     3 files changed, 51 insertions(+), 3 deletions(-)

### Call 3

Command:
    git diff $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) -- plugins/factory/scripts/landing.py tests/test_land.py
Exit: 0
Output:
    +    (tree / "README.md").write_text("edited's one, by hand\ntwo\nthree\n", encoding="utf-8")
    +    _hook(root, "hook says no")
    +    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    +    assert code == 1 and "hook says no" in out["refusals"][0], out
    +    assert "stage: shipped" in (folder / "intent.md").read_text(encoding="utf-8")
    +    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    +    said = "changed since its last review: README.md"
    +    assert said in batch["batch"][0]["signals"], batch
    +    _hook(root, None)
    +    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
    +    assert (code, out["state"]) == (0, "committed"), out
    +    body = _git(tree, "log", "-1", "--format=%B")
    +    assert "Changed since its last review: README.md\n" in body, body
    +    assert metrics.parse_trailers(body)["landed"] == {"by": "person", "unreviewed": 1}
    +    assert factory.landing._unreviewed_at_test(tree, folder, cfg) == [], "landed: nothing read"
    +
    +
     # ---------------------------------------------------------------- a fix asked at landing (104)

     FIX_WORDS = "keep the second line as TWO"

### Call 4

Command:
    grep -n "def _commit_failed" -A12 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1621:def _commit_failed(root: Path, folder: Path) -> bool:
    1622-    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    1623-    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    1624-    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    1625-    if f"\n{factory.LANDED}: " in "\n" + (factory._git(root, "log", "-1", "--format=%B") or ""):
    1626-        return False
    1627-    rel = (folder / "intent.md").relative_to(root).as_posix()
    1628-    return (
    1629-        factory.frontmatter(factory._git(root, "show", f"HEAD:{rel}") or "").get("stage")
    1630-        != "shipped"
    1631-    )
    1632-
    1633-

### Call 5

Command:
    uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 7.96s

