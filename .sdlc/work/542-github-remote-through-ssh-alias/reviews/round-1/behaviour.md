VERDICT: PASS

## Notes

- **End to end:** the intent is Tier 1 and its Approach names no command, so I ran the closest path: both remote readers, `_remote_of('o/r')` and `unavailable()`, on scratch repos with a fake `ssh` on the path.
  - An `scp`-style or `ssh://` alias resolving to `github.com` was found by both readers, with one `ssh -G` call for that host.
  - An alias resolving elsewhere, and one whose `ssh -G` fails, were not GitHub's.
  - Plain `github.com` remotes, SSH and HTTPS, were read without calling `ssh`.
- **Tests:** the change's alias and SSH tests in `tests/test_pull_review.py` passed, 23 of them. The gate record for this round, which used the round scope, is green.
- **checks.md:** the change folder has none, so there is no acceptance check to assess.
- **Not tried:** I did not try a real alias from `~/.ssh/config`, which would have meant writing outside a scratch directory, or a live `review-pr` against GitHub.
- **Machine slots:** my first two calls, both only reading files, exited 75 for lack of slots. I read what mattered with the Read tool or in later calls.
- **State of the change:** it is uncommitted in the worktree, so I read it with `git diff HEAD`.

## Evidence

```
$ uv run --group dev pytest tests/test_pull_review.py -q -k "alias or ssh"
$ git status --short; git diff HEAD -- scripts tests docs README.md
$ uv run --quiet python -c "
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
```
