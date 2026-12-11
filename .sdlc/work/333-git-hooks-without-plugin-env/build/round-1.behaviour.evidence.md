# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 30e92fe2-03a5-4818-a427-3b34bc592766
Task: review

### Call 1

Command:
    ls -R .sdlc/work/333-git-hooks-without-plugin-env && git log --oneline -5 && git status --short && git diff main...HEAD --stat
Exit: 0
Output:
    spec-writer.sessions
    step.md
    77c8a0fd Close 332-host-commands-without-plugin-env
    6de548d6 A host's commands run in the person's environment, not the plugin's own
    82e18623 File 2026-12-11-1
    53731549 Release 1.14.0
    9842970c Close 330-agents-shell-on-windows
     M AGENTS.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/updates.py
     M tests/test_adoption.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/333-git-hooks-without-plugin-env/

### Call 2

Command:
    cat .sdlc/work/333-git-hooks-without-plugin-env/intent.md .sdlc/work/333-git-hooks-without-plugin-env/spec.md .sdlc/work/333-git-hooks-without-plugin-env/plan.md; cat .sdlc/work/333-git-hooks-without-plugin-env/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    git diff
Exit: 0
Output:
    --- a/plugins/factory/scripts/autopilot.py
    +++ b/plugins/factory/scripts/autopilot.py
    @@ -1335,7 +1335,7 @@ def pushed(main: Path, name: str) -> bool:
             return False
         done = subprocess.run(
             ["git", "-C", str(main), "merge-base", "--is-ancestor", sha, upstream],
    -        capture_output=True, encoding="utf-8",
    +        capture_output=True, encoding="utf-8", env=factory.git_env(),
         )  # fmt: skip
         return done.returncode == 0

    diff --git a/plugins/factory/scripts/factory.py b/plugins/factory/scripts/factory.py
    index 252a4284..4cc543d4 100644
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@ -590,8 +590,9 @@ def _git_call(root: Path, args: tuple[str, ...] | list[str], kind: str) -> tuple
             _git_forget()
         try:
    ...
    </persisted-output>

### Call 4

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_adoption.py::test_a_git_hook_finds_the_persons_python tests/test_windows.py::test_git_env_is_host_env_with_its_overrides tests/test_windows.py::test_the_copies_of_host_env_are_sdlc_s tests/test_modules.py::test_every_git_call_gets_git_env tests/test_land.py::test_the_factory_s_git_calls_get_git_env
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 21.90s

### Call 5

Command:
    sed -n '/test_a_git_hook_finds_the_persons_python/,+80p' tests/test_adoption.py; grep -n '"git"' scripts/*.py plugins/factory/scripts/*.py scripts/trackers/*.py; grep -n 'cmd_new\|add_parser("new"\|add_parser("inbox-commit"' -A6 scripts/sdlc.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1119:    git = data.get("git")
    plugins/factory/scripts/factory.py:4934:        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
    plugins/factory/scripts/factory.py:8922:            ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
    plugins/factory/scripts/factory.py:8962:            ["git", "-C", str(root), "ls-files", "--stage", "-z"],
    scripts/trackers/github.py:103:            ["git", "-C", str(self.home), "remote", "-v"], capture_output=True, encoding="utf-8"
    2329:def cmd_new(
    2330-    root: Path,
    2331-    given_slug: str,
    2332-    tier: int,
    2333-    title: str | None,
    2334-    worktree: bool = False,
    2335-    base: str | None = None,
    --
    2450:    return cmd_new(root, args.slug, args.tier, args.title, args.worktree, args.base)
    2451-
    2452-
    2453-def render_template(
    2454-    home: Path, name: str, nid: str, slug: str, stamp: str, heading: str
    2455-) -> tuple[str, str]:
    2456-    """Template `name` as `new` scaffolds it, its placeholders filled, and whose it was (`host` or

### Call 6

Command:
    for c in base inbox-commit close; do uv run --quiet --script scripts/sdlc.py $c --help; done; grep -n 'push\b\|PUSH_POINTS =' scripts/sdlc.py | grep -n 'PUSH_POINTS' ; grep -n 'def cmd_inbox_commit' -A40 scripts/sdlc.py | head -60
Exit: 0
Output:
    9229-    before anything is written."""
    9230-    home = main_root(root)
    9231-    cfg, _, _ = load_config(home)
    9232-    register = register_path(work_dir(home))
    9233-    rel = f"{work_rel(home)}/{register.name}"
    9234-    report: dict = {"commit": None, "entries": [], "refusals": [], "done": []}
    9235-    refusals = report["refusals"]
    9236-    ids = list(dict.fromkeys(i.strip() for i in ids or [] if i.strip()))
    9237-    in_tree = root.resolve() != home.resolve()
    9238-
    9239-    def emit(code: int) -> int:
    9240-        print(json.dumps(report, indent=2, ensure_ascii=False))
    9241-        return code
    9242-
    9243-    if in_tree and not ids:
    9244-        refusals.append("from a change's worktree, name the entries to file: inbox-commit <id>…")
    9245-    if ids and not in_tree:
    9246-        refusals.append("from the main checkout it records the whole register: name no entries")
    9247-    if in_tree and triaged:
    9248-        refusals.append(f"triage's verdicts are recorded from the main checkout ({home})")

### Call 7

Command:
    head -30 .sdlc/work/inbox.md; sed -n '/^def _uv(/,+12p;/^def _run(/,+14p;/^GIT_ID/,+6p' tests/test_adoption.py
Exit: 0
Output:
        "GIT_AUTHOR_EMAIL": "t@t",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@t",
    }

    def _run(cwd: Path, *args: str, path: str | None = None) -> subprocess.CompletedProcess:
        # VIRTUAL_ENV is dropped so uv builds the script's own environment rather than reusing the one
        # these tests run in, which would hide a missing dependency in the script's metadata.
        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
        if path is not None:
            env["PATH"] = path
        return _uv(SCRIPT, cwd, args, env)


    def _git(cwd: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(cwd), *args],
            capture_output=True,
            encoding="utf-8",
            check=True,

### Call 8

Command:
    S=$(mktemp -d) && echo "$S" && mkdir "$S/before" && git -C <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env archive HEAD scripts templates defaults guide .claude-plugin | tar -x -C "$S/before" && cat > "$S/e2e.sh" <<'EOF'
    #!/bin/sh
    # usage: e2e.sh <plugin root> <scratch dir>
    P=$1; D=$2; mkdir -p "$D/bin" "$D/host"
    printf '#!/bin/sh\necho the-persons-python\n' > "$D/bin/python"; chmod +x "$D/bin/python"
    unset VIRTUAL_ENV
    export PATH="$D/bin:$PATH" GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@t GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@t
    q() { git -c core.hooksPath=/dev/null "$@"; }
    s() { echo "== $*"; uv run --quiet --script "$P/scripts/sdlc.py" "$@" > "$D/out" 2>&1; rc=$?; echo "exit $rc"; [ $rc = 0 ] || cat "$D/out"; }
    q init -q --bare "$D/remote.git"
    cd "$D/host" || exit 1
    q init -q -b main; q remote add origin "$D/remote.git"
    mkdir -p .sdlc/work; printf '[git]\npush = ["close"]\n' > .sdlc/config.toml
    printf '.claude/worktrees/\n' > .gitignore; printf '# Ideas\n' > .sdlc/work/inbox.md
    q add -A; q commit -q -m init; q push -q origin main
    for h in pre-commit commit-msg post-commit post-checkout post-merge pre-push post-rewrite pre-rebase reference-transaction; do
      printf '#!/bin/sh\necho "%s $(python -c "import sys; print(sys.prefix)")" >> "%s/hooks.log"\n' "$h" "$D" > .git/hooks/$h; chmod +x .git/hooks/$h
    done
    s new hooked --tier 1 --worktree
    T="$D/host/.claude/worktrees/001-hooked"
    sed 's/^impact:$/impact: none/' "$T/.sdlc/work/001-hooked/intent.md" > "$D/intent" && cp "$D/intent" "$T/.sdlc/work/001-hooked/intent.md"
    echo change > "$T/hooked.txt"; q -C "$T" add -A; q -C "$T" commit -q -m work
    printf '\n## [2026-12-11-1] [idea] Reopen drafts\n\nReopen a draft.\n' >> .sdlc/work/inbox.md
    s inbox-commit
    cd "$T" && s base 001
    s ship 001
    q add -A; q commit -q -m "ship 001"
    cd "$D/host" && s close 001
    echo "--- hooks, by interpreter (count hook prefix)"
    sed 's#\(uv/\).*#\1<plugin env>#' "$D/hooks.log" | sort | uniq -c
    git log --oneline -4
    EOF
    echo ok
Exit: 0
Output:
    <tmp>/tmp.eqtwWKFfVR
    ok

### Call 9

Command:
    sh <tmp>/tmp.eqtwWKFfVR/e2e.sh <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env <tmp>/tmp.eqtwWKFfVR/after
Exit: 0
Output:
    == base 001
    exit 0
    == ship 001
    exit 0
    == close 001
    exit 0
    --- hooks, by interpreter (count hook prefix)
       2 commit-msg the-persons-python
       2 post-checkout the-persons-python
       3 post-commit the-persons-python
       1 post-merge the-persons-python
       1 post-rewrite the-persons-python
       2 pre-commit the-persons-python
       1 pre-push the-persons-python
       1 pre-rebase the-persons-python
      91 reference-transaction the-persons-python
    40f7578 Close 001-hooked
    66b2cb2 ship 001
    aa775ea work
    480f3ab File 2026-12-11-1

### Call 10

Command:
    sh <tmp>/tmp.eqtwWKFfVR/e2e.sh <tmp>/tmp.eqtwWKFfVR/before <tmp>/tmp.eqtwWKFfVR/base-run
Exit: 0
Output:
    == base 001
    exit 0
    == ship 001
    exit 0
    == close 001
    exit 0
    --- hooks, by interpreter (count hook prefix)
       2 commit-msg <home>/.cache/uv/<plugin env>
       2 post-checkout <home>/.cache/uv/<plugin env>
       3 post-commit <home>/.cache/uv/<plugin env>
       1 post-merge <home>/.cache/uv/<plugin env>
       1 post-rewrite <home>/.cache/uv/<plugin env>
       2 pre-commit <home>/.cache/uv/<plugin env>
       1 pre-push <home>/.cache/uv/<plugin env>
       1 pre-rebase <home>/.cache/uv/<plugin env>
      91 reference-transaction <home>/.cache/uv/<plugin env>
    e8b60fd Close 001-hooked
    a95bdbe ship 001
    6c131ca work
    a5791e6 File 2026-12-11-1

