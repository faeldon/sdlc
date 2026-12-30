# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e8b38371-17f2-434f-870e-1fc3390aba75
Task: patch-review

### Call 1

Command:
    git diff fd92a7e6ce66a0aa8695d62b06c2df30950c1a2d --stat && cat .sdlc/work/682-*/build/patch-1.md && ls .sdlc/work/682-*/ .sdlc/work/682-*/build
Exit: 0
Output:
    decisions.md
    findings.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

    .sdlc/work/682-qualifying-account-lands-directly-under-pr/build:
    land-accept.md
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md

### Call 2

Command:
    git status --short | head; git diff fd92a7e6ce66a0aa8695d62b06c2df30950c1a2d -- scripts/closing.py docs/REFERENCE.md; cat .sdlc/work/682-*/build/patch-1.gate.md; ls tests/test_direct_landing.py; cat .sdlc/work/682-*/checks.md
Exit: 0
Output:
    grep -qzE 'answer[[:space:]]+`yes`[[:space:]]+to[[:space:]]+propose[[:space:]]+it' skills/close/pull-request.md
    grep -qF 'direct.preview' skills/close/SKILL.md
    ```

    ## The docs name the direct landing

    R21: each doc says what the direct landing is in prose, so only an edit taking it out could fail
    this.

    ```sh
    grep -qzE 'Landing[[:space:]]+directly:[[:space:]]+`\[git\][[:space:]]+direct`' docs/REFERENCE.md
    grep -qzE 'is[[:space:]]+no[[:space:]]+boundary' docs/REFERENCE.md
    grep -qzE 'a[[:space:]]+ruleset[[:space:]]+stays[[:space:]]+optional' docs/REFERENCE.md
    grep -qzE 'Sdlc-LandedVia:[[:space:]]+way=direct' docs/REFERENCE.md
    grep -qF 'way=direct' scripts/metrics.py
    grep -qF 'way=direct' docs/FEATURES.md
    grep -qF '_push_direct()' AGENTS.md
    grep -qzE 'yes,[[:space:]]+land[[:space:]]+it[[:space:]]+directly' AGENTS.md
    grep -qF 'permission(timeout)' docs/CONTRIBUTING.md
    ```

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_direct_landing.py -k "commit_added" 2>&1 | tail -5; grep -n "_direct_key\|direct\]\[\"approves\|\"approves\"" scripts/closing.py | head -20
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..                                                                       [100%]
    2 passed in 1.93s
    3782:def _direct_key(commands: dict, commit: str) -> str:
    3827:    if c.asked != _direct_key(ran, commit):
    4139:        report["approves"] = _commands_key(ran, c.fold)
    4143:        report["direct"].update(approves=_direct_key(ran, commit), preview=_direct_preview(c, ran))
    4793:    return {**left, "deletes": deletes, "why": why, "command": command, "approves": approves}
    4804:        agreed = left["approves"] is not None and r.asked == left["approves"]
    4919:    asked = dict.fromkeys(("question", "preview", "approves"))
    4925:        asked = {"question": _release_question(r), "approves": r.key,

