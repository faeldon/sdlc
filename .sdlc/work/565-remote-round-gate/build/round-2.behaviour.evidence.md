# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b492184a-01ae-475e-a2c7-725a8ff69751
Task: review

### Call 1

Command:
    git status --short | head -20; cat .sdlc/work/565-remote-round-gate/build/round-2.gate.md 2>/dev/null | head -20; ls .sdlc/work/565-remote-round-gate; grep -n "private" tests/remote_gate.py | head -30
Exit: 0
Output:
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
    build
    checks.md
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md
    1:"""565: this repo's round gate, run on GitHub Actions on the private gate mirror, off this machine.
    12:the clone's `git config gate.mirror` names, only once GitHub says that repo is private, since the
    332:        # which never reach a public repo: only a mirror GitHub says is private gets it.
    333:        private = <redacted>, f"repos/{mirror}", "--jq", ".private")
    334:        if private.returncode or private.stdout.strip() != "true":
    335:            raise Fallback("the gate mirror is not a private repo, or `gh` can't say it is")

### Call 2

Command:
    sed -n 315,350p tests/remote_gate.py; grep -n -i "private" tests/test_remote_gate.py docs/CONTRIBUTING.md | head -20; ls tests/test_remote_gate.py && SDLC_CPUS=2 uv run --group dev pytest tests/test_remote_gate.py -q -n 2 2>&1 | tail -8
Exit: 0
Output:
    tests/test_remote_gate.py:1:"""565: the round gate run on GitHub Actions on the private gate mirror (`tests/remote_gate.py`).
    tests/test_remote_gate.py:58:    key = "private"
    tests/test_remote_gate.py:257:        "private": <redacted> "true\n"}],
    tests/test_remote_gate.py:346:def test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed(
    tests/test_remote_gate.py:350:    GitHub doesn't say is private (a public one, an answer that isn't `true`, one that can't be
    tests/test_remote_gate.py:352:    _plan(world, private=<redacted>
    tests/test_remote_gate.py:354:    assert code == 75 and "not a private repo" in out, out
    tests/test_remote_gate.py:357:    assert asked and asked[0][2:] == ["--jq", ".private"], _gh_calls(world)
    tests/test_remote_gate.py:734:        ({"private": <redacted> 1, "err": said}]}, 75),
    docs/CONTRIBUTING.md:167:the tree and `git commit-tree`, so no branch, index or `HEAD` moves), pushes it to the private
    docs/CONTRIBUTING.md:178:- **The remote couldn't run** (no mirror set, a mirror GitHub doesn't say is private, `gh` not
    docs/CONTRIBUTING.md:199:   account that can push to it. The mirror must be a private repo: the scratch commit carries the
    docs/CONTRIBUTING.md:201:   (`gh api repos/<owner>/<name> --jq .private`) and refuses, falling back, a mirror that isn't
    docs/CONTRIBUTING.md:202:   private or that it can't read. Unset it (`git config --unset gate.mirror`) and the round gate
    tests/test_remote_gate.py
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 12.83s

