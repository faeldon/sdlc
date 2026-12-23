VERDICT: PASS

## Notes

**End-to-end path.** The intent names no command beyond `review-pr` finding the remote and the tracker being available, and `review-pr` needs `gh` and the network. I ran the two readers it relies on instead, `_remote_of()` and `unavailable()`, against a scratch repo.

A wrapper passed a scratch ssh config to `/usr/bin/ssh`, so the real `ssh -G` resolved the aliases and `~/.ssh/config` was left alone. The results match the intent's Outcome:

| Remote | Found by `_remote_of()` | Tracker available | `ssh -G` calls |
|---|---|---|---|
| `git@github-work:o/r.git` | yes | yes | one |
| `ssh://git@github.com-work/o/r.git` | yes | yes | one |
| `git@gitlab-work:o/r.git` | no | no | one |
| `git@no-such-alias:o/r.git` | no | no | one |
| `git@github.com:o/r.git` | yes | yes | none |

**Tests.** The 39 selected tests in `tests/test_pull_review.py` passed. They include the cases for a failing, missing, hanging and unrunnable `ssh`. For the suite, the landing gate record `build/land-1.gate.md` shows PASS with `./check.sh`.

**checks.md.** The change folder has none, so there was no check to read.

**Not run.** `review-pr` itself against a real pull request through an alias, since it needs the network.

## Evidence

```
$ S=/tmp/sdlc542-behaviour-land1-third; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n  HostName github.com\nHost gitlab-work\n  HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/ssh" && chmod +x "$S/bin/ssh" && git init -q "$S/repo" && git -C "$S/repo" remote add origin git@github-work:o/r.git && cat > "$S/e2e.py" <<'EOF'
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
