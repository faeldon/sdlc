# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0b97a9bd-e222-41e6-a63a-e73a906f690d
Task: review

### Call 1

Command:
    cd .sdlc/work/612-tracker-sends-bodies-as-bytes && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD origin/HEAD 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    7cb077bd Close 607-piped-runs-count-as-evidence
    eef1098c A builder's piped test runs count as evidence
    13d6dfd6 Close 594-landing-scans-every-pushed-file
     scripts/trackers/github.py | 17 ++++++++++++++---
     tests/test_windows.py      | 41 +++++++++++++++++++++++++++++++++++++++++
     2 files changed, 55 insertions(+), 3 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/612-tracker-sends-bodies-as-bytes && git diff HEAD~1 -- scripts tests 2>/dev/null | head -5; git diff $(git merge-base HEAD main) -- scripts tests | head -120; ls .sdlc/work/612-tracker-sends-bodies-as-bytes/checks.md 2>&1
Exit: 1
Output:
    +        # no shebang, so it runs on Windows too.
    +        if argv[0] == "gh":
    +            argv = [sys.executable, str(fake), *argv[1:]]
    +        return real_run(argv, *args, **kwargs)
    +
    +    monkeypatch.setattr(subprocess, "run", run)
    +    body = "Filed on the web:\r\nline two\r\n\nOurs: ünïcode\n"
    +    out = github.Tracker(tmp_path, {})._gh("issue", "edit", "1", "--body-file", "-", stdin=body)
    +    sent, _, rest = out.stdout.partition("\n")
    +    assert bytes.fromhex(sent) == body.encode("utf-8")
    +    assert rest == "next\nlast"
    +    assert out.stderr == "é\n"
    +    assert out.returncode == 3
    +    assert out.args[2:] == ["issue", "edit", "1", "--body-file", "-"]
    +
    +
     def _calls(path: Path | str | ast.AST, name: str) -> list[ast.Call]:
         """Every call in `path` (or in source text, or under a parsed node) to a function or method
         named `name`."""
    (eval):1: no matches found: .sdlc/work/612-tracker-sends-bodies-as-bytes/checks.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/612-tracker-sends-bodies-as-bytes && uv run --group dev pytest tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte -q -p no:cacheprovider 2>&1 | tail -5; grep -n "_gh(" scripts/trackers/github.py | head -30
Exit: 0
Stages: 0 0
Output:
    516:        seen = self._gh("pr", "view", named, "--json", PULL_FIELDS)
    590:        made = self._gh(
    607:        out = self._gh(
    640:            self._gh(*args)
    645:        seen = self._gh("issue", "view", ref, "--json", fields)
    657:        seen = self._gh("repo", "view", "--json", "defaultBranchRef")
    688:        out = self._gh(
    700:            out = self._gh(
    705:            out = self._gh(
    709:            owner = self._gh("repo", "view", "--json", "owner", "--jq", ".owner.login")
    712:            out = self._gh(
    731:        return self._gh(*args, stdin=body)
    767:        closed = self._gh(
    775:            self._gh("issue", "edit", url, *(a for n in stages for a in ("--remove-label", n)))
    786:        out = self._gh(
    879:            out = self._gh(
    927:            out = self._gh(
    958:            out = self._gh("api", "--paginate", path)
    990:        made = self._gh(*args, stdin=body)
    1001:        said = self._gh("issue", "comment", str(number), "--body-file", "-", stdin=body)

