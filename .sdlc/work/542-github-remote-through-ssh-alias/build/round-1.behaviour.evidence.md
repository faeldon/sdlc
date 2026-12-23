# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5327d110-0dbf-4469-b50f-2b3a73155313
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; D=.sdlc/work/542-github-remote-through-ssh-alias; ls -R $D; cat $D/intent.md; cat $D/spec.md; cat $D/checks.md; cat $D/decisions.md; cat $D/build/round-1.gate.md | head -60; git log --oneline main..HEAD; git diff main...HEAD --stat -- . ':!.sdlc/work'; git status --short
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/542-github-remote-through-ssh-alias; D=.sdlc/work/542-github-remote-through-ssh-alias; ls -R $D; cat $D/intent.md; cat $D/spec.md; cat $D/checks.md; cat $D/decisions.md; head -60 $D/build/round-1.gate.md; git log --oneline main..HEAD; git diff main...HEAD --stat -- . ':!.sdlc/work'; git status --short
Exit: 75
Output:
    542-github-remote-through-ssh-alias: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 3

Command:
    uv run --group dev pytest tests/test_pull_review.py -q -k "alias or ssh"
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 125 deselected in 19.59s

### Call 4

Command:
    uv run --quiet python -c "
    import importlib.util, os, subprocess, tempfile
    from pathlib import Path
    d = Path(tempfile.mkdtemp())
    (d/'bin').mkdir()
    (d/'bin'/'ssh').write_text('#!/bin/sh\necho \"\$@\" >> \"$(dirname \"\$0\")/log\"\ncase \"\$2\" in github-work) echo hostname github.com;; broken) exit 255;; *) echo hostname example.org;; esac\n' if False else '#!/bin/sh\necho \"\$*\" >> \"\$SSHLOG\"\nfor a; do last=\$a; done\ncase \"\$last\" in *github-work) echo hostname github.com;; *broken) exit 255;; *) echo hostname example.org;; esac\n')
    (d/'bin'/'ssh').chmod(0o755)
    os.environ['PATH'] = str(d/'bin') + os.pathsep + os.environ['PATH']
    os.environ['SSHLOG'] = str(d/'log')
    spec = importlib.util.spec_from_file_location('g', 'scripts/trackers/github.py')
    g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
    for url in ['git@github-work:o/r.git', 'ssh://git@github-work/o/r.git', 'git@other:o/r.git', 'git@broken:o/r.git', 'git@github.com:o/r.git', 'https://github.com/o/r.git']:
        repo = d/str(abs(hash(url))); repo.mkdir()
        subprocess.run(['git','init','-q',str(repo)], check=True)
        subprocess.run(['git','-C',str(repo),'remote','add','origin',url], check=True)
        os.chdir(repo)
        log = d/'log'; log.write_text('')
        import inspect
        a = [repo if n in ('root','cwd','repo') else 'o/r' for n in inspect.signature(g._remote_of).parameters]
        b = [repo for n in inspect.signature(g.unavailable).parameters]
        print(url, '| remote_of:', g._remote_of(*a), '| unavailable:', g.unavailable(*b), '| ssh:', log.read_text().split(chr(10))[:-1])
    "; ssh -G github.com | grep '^hostname '
Exit: 0
Output:
    Traceback (most recent call last):
      File "<string>", line 19, in <module>
        a = [repo if n in ('root','cwd','repo') else 'o/r' for n in inspect.signature(g._remote_of).parameters]
                                                                                      ^^^^^^^^^^^^
    AttributeError: module 'g' has no attribute '_remote_of'
    Pseudo-terminal will not be allocated because stdin is not a terminal.
    hostname github.com

### Call 5

Command:
    git diff main...HEAD -- scripts tests docs README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    git status --short; git diff HEAD -- scripts tests docs README.md
Exit: 0
Output:
    +    _git(host.root, "remote", "set-url", "origin", "git@github-work:o/r.git")
    +    module = sdlc._tracker_module("github")
    +    fake = host.tmp / "bin" / "ssh"
    +    if how == "absent":
    +        which = module.shutil.which
    +        host.monkeypatch.setattr(
    +            module.shutil, "which", lambda name, *a: None if name == "ssh" else which(name, *a)
    +        )
    +    elif how == "hangs":
    +        host.monkeypatch.setattr(module, "SSH_TIMEOUT", 0.2)
    +        fake.write_text("#!/bin/sh\nexec sleep 30\n", encoding="utf-8", newline="\n")
    +    else:
    +        fake.write_text("#!/nonexistent/sh\n", encoding="utf-8", newline="\n")
    +    assert _readings(host) == (False, False)
    +    assert how != "absent" or ssh() == []
    +
    +
     def test_a_draft_pull_request_is_read_and_said_to_be_one(host) -> None:
         """R1: it is reviewed like any other."""
         host.pull({"src/drafts.py": EDITED})

### Call 7

Command:
    uv run --quiet python -c "
    import importlib.util, os, subprocess, tempfile
    from pathlib import Path
    d = Path(tempfile.mkdtemp())
    (d/'bin').mkdir()
    (d/'bin'/'ssh').write_text('#!/bin/sh\necho \"\$*\" >> \"\$SSHLOG\"\ncase \"\$2\" in github-work) echo hostname github.com;; broken) exit 255;; *) echo hostname example.org;; esac\n')
    (d/'bin'/'ssh').chmod(0o755)
    os.environ['PATH'] = str(d/'bin') + os.pathsep + os.environ['PATH']
    os.environ['SSHLOG'] = str(d/'log')
    spec = importlib.util.spec_from_file_location('g', 'scripts/trackers/github.py')
    g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
    for i, url in enumerate(['git@github-work:o/r.git', 'ssh://git@github-work/o/r.git', 'git@other:o/r.git', 'git@broken:o/r.git', 'git@github.com:o/r.git', 'https://github.com/o/r.git']):
        repo = d/str(i)
        subprocess.run(['git','init','-q',str(repo)], check=True)
        subprocess.run(['git','-C',str(repo),'remote','add','origin',url], check=True)
        (d/'log').write_text('')
        t = g.Tracker(repo, {})
        print(url, '| remote:', t._remote_of('o/r'), '| unavailable:', t.unavailable(), '| ssh:', (d/'log').read_text().splitlines())
    "
Exit: 0
Output:
    git@github-work:o/r.git | remote: origin | unavailable: None | ssh: ['-G github-work']
    ssh://git@github-work/o/r.git | remote: origin | unavailable: None | ssh: ['-G github-work']
    git@other:o/r.git | remote: None | unavailable: no remote on github.com | ssh: ['-G other']
    git@broken:o/r.git | remote: None | unavailable: no remote on github.com | ssh: ['-G broken']
    git@github.com:o/r.git | remote: origin | unavailable: None | ssh: []
    https://github.com/o/r.git | remote: origin | unavailable: None | ssh: []

