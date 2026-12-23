# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ae445ff5-951c-46fd-80d3-85a0e914706a
Task: review

### Call 1

Command:
    cd .sdlc/work/542-github-remote-through-ssh-alias && ls . build reviews reviews/*; cat intent.md checks.md; cat decisions.md 2>/dev/null; cat build/round-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git log --oneline -6; git status --short; git diff --stat main...HEAD; grep -n "SSH_TIMEOUT\|_ssh_host" -r plugins scripts tests; grep -n "no_ssh_to_ask" -B25 -A20 tests/test_pull_review.py
Exit: 0
Output:
    454-    """No `ssh` on the path, one that answers too late or one that won't start: the alias stays
    455-    unknown and nothing raises."""
    456-    host.pull({"src/drafts.py": EDITED})
    457-    _git(host.root, "remote", "set-url", "origin", "git@github-work:o/r.git")
    458-    module = sdlc._tracker_module("github")
    459-    fake = host.tmp / "bin" / "ssh"
    460-    if how == "absent":
    461-        which = module.shutil.which
    462-        host.monkeypatch.setattr(
    463-            module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
    464-        )
    465-    elif how == "hangs":
    466-        host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
    467-        # It would say github.com, too late: only the timeout leaves the alias unknown.
    468-        late = "#!/bin/sh\nsleep 3\necho 'hostname github.com'\n"
    469-        fake.write_text(late, encoding="utf-8", newline="\n")
    470-    else:
    471-        fake.write_text("#!/nonexistent/sh\n", encoding="utf-8", newline="\n")
    472-    assert _readings(host) == (False, False)
    473-    assert how != "absent" or ssh() == []

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; git diff main...HEAD --stat; git diff; sed -n 370,425p tests/test_pull_review.py
Exit: 0
Output:
        another host, one `ssh` can't read and a URL ssh never sees aren't."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", url)
        assert _readings(host) == ours


    @pytest.mark.parametrize("url", ["git@github.com:o/r.git", "git@github-work:o/r.git"])
    def test_a_partial_clone_s_remote_is_read(host, ssh, url) -> None:
        """`git remote -v` ends a partial clone's fetch line with its filter, `[blob:none]`."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", url)
        _git(host.root, "config", "remote.origin.promisor", "true")
        _git(host.root, "config", "remote.origin.partialclonefilter", "blob:none")
        assert "(fetch) [blob:none]" in _git(host.root, "remote", "-v")
        assert _readings(host) == (True, True)


    def test_a_remote_on_github_never_asks_ssh(host, ssh) -> None:
        """A remote that says github.com is read as it always was, even beside an alias of the same
        repo that comes first."""

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; sed -n 135,160p scripts/trackers/github.py; grep -n "def _tracker_module\|def tracker(" -A20 scripts/sdlc.py | head -60
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; sed -n 135,160p scripts/trackers/github.py; grep -n -A20 "def _tracker_module\|def tracker(" scripts/sdlc.py
Exit: 0
Output:
    8921-    """`scripts/trackers/<name>.py`, loaded by path once."""
    8922-    mod = _TRACKERS.get(name)
    8923-    if mod is None:
    8924-        spec = importlib.util.spec_from_file_location(
    8925-            f"sdlc_tracker_{name}", TRACKER_DIR / f"{name}.py"
    8926-        )
    8927-        mod = importlib.util.module_from_spec(spec)
    8928-        spec.loader.exec_module(mod)
    8929-        _TRACKERS[name] = mod
    8930-    return mod
    8931-
    8932-
    8933-def archive_unavailable(home: Path, cfg: dict) -> str | None:
    8934-    """Why close can't archive here, or None when it can. Reads no network."""
    8935-    target = cfg["archive"]["target"]
    8936-    if target == "none":
    8937-        return "archive.target is none"
    8938-    if target not in ARCHIVE_TARGETS:
    8939-        return f"archive.target {target!r} isn't one of {'|'.join(ARCHIVE_TARGETS)}"
    8940-    return tracker(home, cfg).unavailable()

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest tests/test_pull_review.py -q -p no:cacheprovider -k "ssh or alias or partial_clone or option or remote"
Exit: 0
Output:
    ......................................                                   [100%]
    38 passed, 112 deselected in 18.32s

### Call 7

Command:
    S=$(mktemp -d); echo "$S"; cp -R <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias/{scripts,tests,templates,defaults,guide,pyproject.toml,uv.lock,.claude-plugin,plugins} "$S"/ && sed -i '' 's/, timeout=SSH_TIMEOUT,$/,/' "$S"/scripts/trackers/github.py && grep -n "stdin=subprocess.DEVNULL" "$S"/scripts/trackers/github.py
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 8

Command:
    mkdir -p "${TMPDIR:-/tmp}/beh542r2" && cp -R <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias/{scripts,tests,templates,defaults,guide,pyproject.toml,uv.lock,.claude-plugin,plugins} "${TMPDIR:-/tmp}/beh542r2"/ && sed -i '' 's/, timeout=SSH_TIMEOUT,$/,/' "${TMPDIR:-/tmp}/beh542r2"/scripts/trackers/github.py && grep -n "stdin=subprocess.DEVNULL" "${TMPDIR:-/tmp}/beh542r2"/scripts/trackers/github.py
Exit: 0
Output:
    210:                        errors="replace", stdin=subprocess.DEVNULL,
    466:                capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,

### Call 9

Command:
    cd "${TMPDIR:-/tmp}/beh542r2" && PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest "tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written" -q -p no:cacheprovider
Exit: 1
Output:
                host.monkeypatch.setattr(
                    module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
                )
            elif how == "hangs":
                host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
                # It would say github.com, too late: only the timeout leaves the alias unknown.
                late = "#!/bin/sh\nsleep 3\necho 'hostname github.com'\n"
                fake.write_text(late, encoding="utf-8", newline="\n")
            else:
                fake.write_text("#!/nonexistent/sh\n", encoding="utf-8", newline="\n")
    >       assert _readings(host) == (False, False)
    E       assert (True, True) == (False, False)
    E
    E         At index 0 diff: True != False
    E         Use -v to get more diff

    tests/test_pull_review.py:472: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_review.py::test_with_no_ssh_to_ask_a_remote_is_read_as_written[hangs]
    1 failed, 2 passed in 61.14s (0:01:01)

### Call 10

Command:
    D="${TMPDIR:-/tmp}/beh542r2-e2e"; mkdir -p "$D/bin" "$D/repo" && printf '#!/bin/sh\ncase "$2" in github-work) n=github.com ;; broken) exit 255 ;; *) n=$2 ;; esac\necho "hostname $n"\n' > "$D/bin/ssh" && printf '#!/bin/sh\nexit 0\n' > "$D/bin/gh" && chmod +x "$D/bin/ssh" "$D/bin/gh" && git init -q "$D/repo" && git -C "$D/repo" remote add origin git@github-work:o/r.git && printf 'import importlib.util, pathlib, sys\ns = importlib.util.spec_from_file_location("g", sys.argv[1])\ng = importlib.util.module_from_spec(s); s.loader.exec_module(g)\nfor url in sys.argv[3:]:\n    import subprocess\n    subprocess.run(["git", "-C", sys.argv[2], "remote", "set-url", "origin", url], check=True)\n    t = g.Tracker(pathlib.Path(sys.argv[2]), {})\n    print(url, "->", repr(t._remote_of("o/r")), repr(t.unavailable()))\n' > "$D/demo.py" && PATH="$D/bin:$PATH" python3 -B "$D/demo.py" "$PWD/scripts/trackers/github.py" "$D/repo" git@github-work:o/r.git ssh://git@github-work/o/r.git git@gitlab-work:o/r.git git@broken:o/r.git git@github.com:o/r.git
Exit: 0
Output:
    git@github-work:o/r.git -> 'origin' None
    ssh://git@github-work/o/r.git -> 'origin' None
    git@gitlab-work:o/r.git -> None 'no remote on github.com'
    git@broken:o/r.git -> None 'no remote on github.com'
    git@github.com:o/r.git -> 'origin' None

