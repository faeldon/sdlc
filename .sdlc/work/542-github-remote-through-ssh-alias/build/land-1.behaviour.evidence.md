# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 13bb3e38-36e8-4c62-b90d-e5728e129eaf
Task: land-review

### Call 1

Command:
    git diff --stat b27aa67df16684bb72996d6e77169345df68415c...HEAD && ls .sdlc/work/542-github-remote-through-ssh-alias .sdlc/work/542-github-remote-through-ssh-alias/build .sdlc/work/542-github-remote-through-ssh-alias/reviews/* && echo "cpus=$SDLC_CPUS"
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    git diff --stat b27aa67df16684bb72996d6e77169345df68415c...HEAD && ls .sdlc/work/542-github-remote-through-ssh-alias .sdlc/work/542-github-remote-through-ssh-alias/build .sdlc/work/542-github-remote-through-ssh-alias/reviews/*; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    round-2.gate.md
    round-2.md

    .sdlc/work/542-github-remote-through-ssh-alias/reviews/land-1:

    .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/542-github-remote-through-ssh-alias/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    cpus=1

### Call 3

Command:
    git diff b27aa67df16684bb72996d6e77169345df68415c...HEAD -- scripts tests docs
Exit: 0
Output:
    +    fake = host.tmp / "bin" / "ssh"
    +    if how == "absent":
    +        which = module.shutil.which
    +        host.monkeypatch.setattr(
    +            module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
    +        )
    +    elif how == "hangs":
    +        host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
    +        # It would say github.com, too late: only the timeout leaves the alias unknown.
    +        late = "#!/bin/sh\nsleep 3\necho 'hostname github.com'\n"
    +        fake.write_text(late, encoding="utf-8", newline="\n")
    +    else:
    +        fake.write_text("#!/nonexistent/sh\n", encoding="utf-8", newline="\n")
    +    assert _readings(host) == (False, False)
    +    assert how != "absent" or ssh() == []
    +
    +
     def test_a_draft_pull_request_is_read_and_said_to_be_one(host) -> None:
         """R1: it is reviewed like any other."""
         host.pull({"src/drafts.py": EDITED})

### Call 4

Command:
    S=$(mktemp -d) && mkdir "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/ssh" && chmod +x "$S/bin/ssh" && git init -q "$S/repo" && git -C "$S/repo" remote add origin git@github-work:o/r.git && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, os, pathlib, subprocess, sys
    S = pathlib.Path(sys.argv[1]); wt = pathlib.Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("gh_tracker", wt / "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    os.environ["PATH"] = f"{S}/bin:/opt/homebrew/bin:" + os.environ["PATH"]
    for url in ["git@github-work:o/r.git", "ssh://git@github.com-work/o/r.git", "git@gitlab-work:o/r.git", "git@no-such-alias:o/r.git", "git@github.com:o/r.git"]:
        subprocess.run(["git", "-C", str(S / "repo"), "remote", "set-url", "origin", url], check=True)
        t = m.Tracker.__new__(m.Tracker); t.home = S / "repo"; t._ssh_hosts = {}
        (S / "ssh.log").write_text("")
        print(url, "| remote_of:", t._remote_of("o/r"), "| unavailable:", t.unavailable(), "| ssh calls:", (S / "ssh.log").read_text().split("\n")[:-1])
    EOF
    uv run --quiet --no-project python -I "$S/e2e.py" "$S" "$PWD"
Exit: 0
Output:
    git@github-work:o/r.git | remote_of: origin | unavailable: None | ssh calls: ['-G github-work']
    ssh://git@github.com-work/o/r.git | remote_of: origin | unavailable: None | ssh calls: ['-G github.com-work']
    git@gitlab-work:o/r.git | remote_of: None | unavailable: no remote on github.com | ssh calls: ['-G gitlab-work']
    git@no-such-alias:o/r.git | remote_of: None | unavailable: no remote on github.com | ssh calls: ['-G no-such-alias']
    git@github.com:o/r.git | remote_of: origin | unavailable: None | ssh calls: []

### Call 5

Command:
    uv run --group dev pytest tests/test_pull_review.py -q -k "ssh or partial_clone or remote_on_github or asked_once or reads_as_an_option or remote_is_known"
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 111 deselected in 89.06s (0:01:29)

## Run 2

Session: 289e2a03-41b2-4709-a6a4-72b528f17967
Task: land-mend
Replaced: f126ed576f272f55

### Call 1

Command:
    cd .sdlc/work/542-github-remote-through-ssh-alias && ls . build reviews reviews/*
Exit: 0
Output:
    round-1
    round-2

    reviews/land-1:
    behaviour.md

    reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md

### Call 2

Command:
    git diff b27aa67df16684bb72996d6e77169345df68415c...HEAD --stat; git diff b27aa67df16684bb72996d6e77169345df68415c...HEAD -- . ':!.sdlc/work'
Exit: 0
Output:
    +    fake = host.tmp / "bin" / "ssh"
    +    if how == "absent":
    +        which = module.shutil.which
    +        host.monkeypatch.setattr(
    +            module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
    +        )
    +    elif how == "hangs":
    +        host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
    +        # It would say github.com, too late: only the timeout leaves the alias unknown.
    +        late = "#!/bin/sh\nsleep 3\necho 'hostname github.com'\n"
    +        fake.write_text(late, encoding="utf-8", newline="\n")
    +    else:
    +        fake.write_text("#!/nonexistent/sh\n", encoding="utf-8", newline="\n")
    +    assert _readings(host) == (False, False)
    +    assert how != "absent" or ssh() == []
    +
    +
     def test_a_draft_pull_request_is_read_and_said_to_be_one(host) -> None:
         """R1: it is reviewed like any other."""
         host.pull({"src/drafts.py": EDITED})

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; W=.sdlc/work/542-github-remote-through-ssh-alias; cat $W/intent.md $W/decisions.md $W/decision.md $W/build/land-1.gate.md | head -250; ls $W/checks.md $W/spec.md
Exit: 1
Output:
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
    ls: .sdlc/work/542-github-remote-through-ssh-alias/checks.md: No such file or directory
    ls: .sdlc/work/542-github-remote-through-ssh-alias/spec.md: No such file or directory

### Call 4

Command:
    echo "$SDLC_CPUS"; cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; git status --short | head; cat .sdlc/work/542-github-remote-through-ssh-alias/reviews/land-1/behaviour.md
Exit: 0
Output:
    **Not run.** `review-pr` itself against a real pull request through an alias, since it needs the network. My first command exited 75 because the machine's slots stayed short, and it ran on the retry.

    ## Evidence

    ```
    $ S=$(mktemp -d) && mkdir "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ss
    import importlib.util, os, pathlib, subprocess, sys
    S = pathlib.Path(sys.argv[1]); wt = pathlib.Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("gh_tracker", wt / "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    os.environ["PATH"] = f"{S}/bin:/opt/homebrew/bin:" + os.environ["PATH"]
    for url in ["git@github-work:o/r.git", "ssh://git@github.com-work/o/r.git", "git@gitlab-work:o/r.git", "git@no-such-alias:o/r.git", "git@github.com:o/r.git"]:
        subprocess.run(["git", "-C", str(S / "repo"), "remote", "set-url", "origin", url], check=True)
        t = m.Tracker.__new__(m.Tracker); t.home = S / "repo"; t._ssh_hosts = {}
        (S / "ssh.log").write_text("")
        print(url, "| remote_of:", t._remote_of("o/r"), "| unavailable:", t.unavailable(), "| ssh calls:", (S / "ssh.log").read_text().split("\n")[:-1])
    EOF
    uv run --quiet --no-project python -I "$S/e2e.py" "$S" "$PWD"
    $ uv run --group dev pytest tests/test_pull_review.py -q -k "ssh or partial_clone or remote_on_github or asked_once or reads_as_an_option or remote_is_known"
    ```

### Call 5

Command:
    S=/tmp/sdlc542-behaviour-land1-retry; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/ssh" && chmod +x "$S/bin/ssh" && git init -q "$S/repo" && git -C "$S/repo" remote add origin git@github-work:o/r.git && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, os, pathlib, subprocess, sys
    S = pathlib.Path(sys.argv[1]); wt = pathlib.Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("gh_tracker", wt / "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    os.environ["PATH"] = f"{S}/bin:/opt/homebrew/bin:" + os.environ["PATH"]
    for url in ["git@github-work:o/r.git", "ssh://git@github.com-work/o/r.git", "git@gitlab-work:o/r.git", "git@no-such-alias:o/r.git", "git@github.com:o/r.git"]:
        subprocess.run(["git", "-C", str(S / "repo"), "remote", "set-url", "origin", url], check=True)
        t = m.Tracker.__new__(m.Tracker); t.home = S / "repo"; t._ssh_hosts = {}
        (S / "ssh.log").write_text("")
        print(url, "| remote_of:", t._remote_of("o/r"), "| unavailable:", t.unavailable(), "| ssh calls:", (S / "ssh.log").read_text().split("\n")[:-1])
    EOF
    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
Exit: 0
Output:
    git@github-work:o/r.git | remote_of: origin | unavailable: None | ssh calls: ['-G github-work']
    ssh://git@github.com-work/o/r.git | remote_of: origin | unavailable: None | ssh calls: ['-G github.com-work']
    git@gitlab-work:o/r.git | remote_of: None | unavailable: no remote on github.com | ssh calls: ['-G gitlab-work']
    git@no-such-alias:o/r.git | remote_of: None | unavailable: no remote on github.com | ssh calls: ['-G no-such-alias']
    git@github.com:o/r.git | remote_of: origin | unavailable: None | ssh calls: []

### Call 6

Command:
    uv run --group dev pytest tests/test_pull_review.py -q -k "ssh or partial_clone or remote_on_github or asked_once or reads_as_an_option or remote_is_known"
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 111 deselected in 19.48s

## Run 3

Session: 74761738-d46e-439e-ad31-ef450692abe0
Task: land-reask
Replaced: 2778eca49323af85

### Call 1

Command:
    git diff b27aa67df16684bb72996d6e77169345df68415c...HEAD -- . ':(exclude).sdlc/work' ; git diff --stat b27aa67df16684bb72996d6e77169345df68415c...HEAD
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../runs/arbiter.sessions                          |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |  14 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  78 +++
     .../runs/machine-waits.jsonl                       |  68 ++
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../runs/session-start.jsonl                       |  10 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   5 +-
     scripts/trackers/github.py                         |  74 ++-
     tests/test_pull_review.py                          | 128 ++++
     46 files changed, 2262 insertions(+), 15 deletions(-)

### Call 2

Command:
    W=.sdlc/work/542-github-remote-through-ssh-alias; ls -R $W; cat $W/intent.md $W/spec.md $W/checks.md $W/decisions.md; cat $W/build/*.gate.md; cat $W/reviews/land-1/behaviour.md
Exit: 0
Output:
    **Not run.** `review-pr` itself against a real pull request through an alias, since it needs the network.

    ## Evidence

    ```
    $ S=/tmp/sdlc542-behaviour-land1-retry; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nex
    import importlib.util, os, pathlib, subprocess, sys
    S = pathlib.Path(sys.argv[1]); wt = pathlib.Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("gh_tracker", wt / "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    os.environ["PATH"] = f"{S}/bin:/opt/homebrew/bin:" + os.environ["PATH"]
    for url in ["git@github-work:o/r.git", "ssh://git@github.com-work/o/r.git", "git@gitlab-work:o/r.git", "git@no-such-alias:o/r.git", "git@github.com:o/r.git"]:
        subprocess.run(["git", "-C", str(S / "repo"), "remote", "set-url", "origin", url], check=True)
        t = m.Tracker.__new__(m.Tracker); t.home = S / "repo"; t._ssh_hosts = {}
        (S / "ssh.log").write_text("")
        print(url, "| remote_of:", t._remote_of("o/r"), "| unavailable:", t.unavailable(), "| ssh calls:", (S / "ssh.log").read_text().split("\n")[:-1])
    EOF
    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
    $ uv run --group dev pytest tests/test_pull_review.py -q -k "ssh or partial_clone or remote_on_github or asked_once or reads_as_an_option or remote_is_known"
    ```

### Call 3

Command:
    S=/tmp/sdlc542-behaviour-land1-third; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/ssh" && chmod +x "$S/bin/ssh" && git init -q "$S/repo" && git -C "$S/repo" remote add origin git@github-work:o/r.git && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, os, pathlib, subprocess, sys
    S = pathlib.Path(sys.argv[1]); wt = pathlib.Path(sys.argv[2])
    spec = importlib.util.spec_from_file_location("gh_tracker", wt / "scripts/trackers/github.py")
    m = importlib.util.module_from_spec(spec); sys.modules[spec.name] = m; spec.loader.exec_module(m)
    os.environ["PATH"] = f"{S}/bin:/opt/homebrew/bin:" + os.environ["PATH"]
    for url in ["git@github-work:o/r.git", "ssh://git@github.com-work/o/r.git", "git@gitlab-work:o/r.git", "git@no-such-alias:o/r.git", "git@github.com:o/r.git"]:
        subprocess.run(["git", "-C", str(S / "repo"), "remote", "set-url", "origin", url], check=True)
        t = m.Tracker.__new__(m.Tracker); t.home = S / "repo"; t._ssh_hosts = {}
        (S / "ssh.log").write_text("")
        print(url, "| remote_of:", t._remote_of("o/r"), "| unavailable:", t.unavailable(), "| ssh calls:", (S / "ssh.log").read_text().split("\n")[:-1])
    EOF
    uv run --quiet --no-project python -I -B "$S/e2e.py" "$S" "$PWD"
Exit: 0
Output:
    git@github-work:o/r.git | remote_of: origin | unavailable: None | ssh calls: ['-G github-work']
    ssh://git@github.com-work/o/r.git | remote_of: origin | unavailable: None | ssh calls: ['-G github.com-work']
    git@gitlab-work:o/r.git | remote_of: None | unavailable: no remote on github.com | ssh calls: ['-G gitlab-work']
    git@no-such-alias:o/r.git | remote_of: None | unavailable: no remote on github.com | ssh calls: ['-G no-such-alias']
    git@github.com:o/r.git | remote_of: origin | unavailable: None | ssh calls: []

### Call 4

Command:
    uv run --group dev pytest tests/test_pull_review.py -q -k "ssh or partial_clone or remote_on_github or asked_once or reads_as_an_option or remote_is_known"
Exit: 0
Output:
    .......................................                                  [100%]
    39 passed, 111 deselected in 23.43s

