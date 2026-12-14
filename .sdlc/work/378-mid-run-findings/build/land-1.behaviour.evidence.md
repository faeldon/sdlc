# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8bc2c257-27f2-4927-9f87-3fadb8ec9de3
Task: land-review

### Call 1

Command:
    ls .sdlc/work/378-mid-run-findings .sdlc/work/378-mid-run-findings/*/ ; git log --oneline 35a491814563b17d2339ebb7e936dd8940127331..HEAD; git diff --stat 35a491814563b17d2339ebb7e936dd8940127331...HEAD; git status --short
Exit: 0
Output:
     scripts/sdlc.py                                    |   10 +-
     tests/prompts/direct.txt                           |    2 +-
     tests/test_autopilot.py                            |   50 +
     tests/test_board.py                                |   23 +
     tests/test_factory_agent.py                        |   46 +
     tests/test_factory_decisions.py                    |  195 +
     tests/test_factory_docs.py                         |   62 +-
     tests/test_factory_edits.py                        |   96 +
     tests/test_factory_loop.py                         |  218 ++
     tests/test_feature_map.py                          |   11 +
     tests/test_machine.py                              |   11 +
     tests/test_retro.py                                |   10 +-
     tests/test_sdlc.py                                 |   32 +
     95 files changed, 9608 insertions(+), 83 deletions(-)
     M .sdlc/work/378-mid-run-findings/build/land-accept.md
     M .sdlc/work/378-mid-run-findings/runs/land-step.md
     M .sdlc/work/378-mid-run-findings/runs/land-times.jsonl
     M .sdlc/work/378-mid-run-findings/runs/machine-use.jsonl
     M .sdlc/work/378-mid-run-findings/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/378-mid-run-findings/build/land-1.gate.md

### Call 2

Command:
    git diff 35a491814563b17d2339ebb7e936dd8940127331...HEAD -- plugins/factory/scripts scripts
Exit: 0
Output:
                    "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip
             return {
                 **out,
    @@ -837,7 +838,8 @@ def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
         ESCALATE whose approver asks to reconsider the approach or gives a `gate` reason, an open
         default a reviewer or the approver raised that no later build made (`unbuilt_defaults()`,
         218), which `finish()` would otherwise answer and land unbuilt, or an acceptance check
    -    `read_only_command()` refuses. Skills' cases, and what `land-check`
    +    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, or a
    +    blocking line autopilot answered `add a requirement:`. Skills' cases, and what `land-check`
         excludes, are read at landing (`land_batch()`)."""
         causes = contract_lines(folder)
         base = factory._base(tree)
    @@ -854,10 +856,18 @@ def hold_causes(main: Path, tree: Path, folder: Path, mine: dict) -> list[str]:
                 causes.append("the approver asks to reconsider the approach")
             if any(r["kind"] == "gate" for r in factory.escalation_reasons(folder)):
                 causes.append("the approver escalated on the gate")
    -    open_lines = [d for d in factory.read_ledger(folder) if d["open"]]
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/work/378-mid-run-findings/reviews/round-2/behaviour.md; cat .sdlc/work/378-mid-run-findings/build/round-2.behaviour.evidence.md | head -200
Exit: 0
Output:
        echo "--- ledger"; cat "$R/.git/sdlc-factory-records.jsonl" 2>/dev/null || ls "$R/.git"
        plugins/factory/scripts/landing.py:858:SIGNAL_KINDS = (
        plugins/factory/scripts/landing.py:1071:    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
        plugins/factory/scripts/autopilot.py:195:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
        plugins/factory/scripts/autopilot.py:196:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
        tests/test_land.py:4366:    assert "behind" in factory.landing.SIGNAL_KINDS
        tests/test_land.py:6482:    assert factory.landing.SIGNAL_KINDS.index("probe") == (
        tests/test_land.py:6483:        factory.landing.SIGNAL_KINDS.index("cases") + 1
        tests/test_autopilot.py:231:    base = {k: ap.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
        tests/test_autopilot.py:259:    `SIGNAL_KINDS`; and `land-check` prints them as `signal_kinds`."""
        tests/test_autopilot.py:308:    assert set(kinds) <= set(L.SIGNAL_KINDS)
        tests/test_autopilot.py:309:    assert set(kinds) == set(L.SIGNAL_KINDS) - {"unread"}, "every kind reached"
        tests/test_autopilot.py:389:    assert "probe" in factory.landing.SIGNAL_KINDS
        4:plugins/factory/README.md-968-escalated = 3
        7:plugins/factory/README.md-971-unreviewed = 2

    ### Call 8

    Command:
        bash /private/tmp/bh378/e2e2.sh

### Call 4

Command:
    ls /private/tmp/bh378 2>/dev/null; cat /private/tmp/bh378/e2e2.sh; cat <path-to-clone>/.claude/worktrees/378-mid-run-findings/.sdlc/work/378-mid-run-findings/build/land-accept.md; git -C <path-to-clone>/.claude/worktrees/378-mid-run-findings log --oneline d0f62138~8..d0f62138~1
Exit: 0
Output:
    - REFERENCE drops the redundant version clause: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: d0f62138ed3fd41d
    By: train

    - Docs name directions, findings and the amendment: exit 0, passed
        (no output)
    - REFERENCE drops the redundant version clause: exit 0, passed
        (no output)
    35a49181 Keep a user-only skill's write steps the person's, even when a model reads its SKILL.md
    1fdd9f30 Close 375-checks-count-and-quiet-history
    56121435 Count a checks.md check as a requirement's proof in every factory role, and keep barely-run blocks out of the machine history
    c6a9a57e Retire 2026-12-12-13
    9a3dd56b Close 376-bash-rules-keep-holds
    0186b5bb Let per-command holds reach hosts whose Bash rules the wrapper can't change
    470cfa14 Close 373-round-gate-narrows

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py ask --help; uv run --quiet --script plugins/factory/scripts/factory.py answer --help; grep -n 'def _recorded' -A20 tests/factory_helpers.py; grep -n 'kind.*finding\|"finding"' plugins/factory/scripts/factory.py; grep -n '^def cmd_ask' -A95 plugins/factory/scripts/factory.py; grep -n '^def cmd_answer' -A80 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3681-    (`early_lines()`), so the record says the whole of where the run stands. A `parked` stop's
    3682-    sentences name the park's resource and holder."""
    3683-    ident = change.split("-", 1)[0]
    3684-    park = park or {}
    3685-    words = {"id": ident, "resource": park.get("resource") or "the resource",
    3686-             "holder": park.get("holder") or "unknown"}  # fmt: skip
    3687-    lines = [f"STOPPED: {way}", f"NEXT: {WAYS[way].format(**words)}", ""]
    3688-    lines += [WAYS_WHY[way].format(**words), ""]
    3689-    lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
    3690-    lines += early_lines(stuck, untestable)
    3691-    return "\n".join(lines) + "\n"
    3692-
    3693-
    3694-def early_lines(stuck: list[str], untestable: list[str]) -> list[str]:
    3695-    """The lines a record carries for a run stopped early (`early_stop()`): `- STUCK:` for each
    3696-    change its arbiter kept two rounds running, `- UNTESTABLE:` for each requirement its builder
    3697-    says no test can show. For the board's card; the loop never reads them back."""
    3698-    lines = [f"- STUCK: {' '.join(s.split())}" for s in stuck or ()]
    3699-    return lines + [f"- UNTESTABLE: {' '.join(u.split())}" for u in untestable or ()]
    3700-

### Call 6

Command:
    mkdir -p /private/tmp/bh378-land1 && cat > /private/tmp/bh378-land1/e2e.sh <<'EOF'
    set -u
    W=<path-to-clone>/.claude/worktrees/378-mid-run-findings
    R=$(mktemp -d /private/tmp/bh378-land1/run.XXXXXX)/repo
    F="$R/.sdlc/work/008-reopen-drafts"
    mkdir -p "$R" && cd "$R"
    git init -q -b main && echo "a repo" > README.md && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm init
    git checkout -q -b 008-reopen-drafts
    mkdir -p "$F/runs" "$F/build"
    printf -- '---\nid: 008\nslug: reopen-drafts\ntier: 2\nimpact: minor\nstage: build\ncreated: 2026-10-01\nupdated: 2026-10-02\nidea:\n---\n\n# 008 — Reopen saved drafts\n\n## Problem\n\nDrafts are lost.\n' > "$F/intent.md"
    printf -- '# 008 — spec\n\n## Requirements\n\n- **R1.** One draft per user, and `test_one` fails on two.\n- **R2.** Old drafts go:\n  - `test_old`\n\n## Design\n\nA table.\n' > "$F/spec.md"
    printf 'plan\n' > "$F/plan.md"
    fac() { echo "--- factory $*"; uv run --quiet --script $W/plugins/factory/scripts/factory.py "$@"; echo "[exit $?]"; }
    printf 'Keep the screen in this change.\n' > "$F/runs/tell.md"
    fac tell 008 --to direction
    printf 'second words\n' > "$F/runs/tell.md"
    export SDLC_FACTORY_AGENT_SESSION=1; fac tell 008 --to direction; unset SDLC_FACTORY_AGENT_SESSION
    fac tell 008 --to D9
    rm "$F/runs/tell.md"
    printf 'Built.\n- FINDING: The spec R1 assumes one draft per user;\n  the code allows many.\n`- FINDING: a backticked one`\n- DECISION: [blocking] The person asks for an archive page no requirement covers.\n  - OPTION: add a requirement: The archive page lists old drafts, and `test_archive` fails without. — checkable\n  - OPTION: leave it out — smaller\n  - WHY: asked for\n' > "$F/build/round-1.md"
    printf '\n## Evidence\n\n$ true\n' >> "$F/build/round-1.md"
    (cd $W/tests && uv run --project $W --group dev python -c "import sys,pathlib; sys.path[:0]=['.','..']; from factory_helpers import _recorded; _recorded(pathlib.Path(sys.argv[1]))" "$F/build/round-1.md"); echo "[record $?]"
    fac decisions 008
    fac decisions 008
    fac verdicts 008
    echo "--- status"; uv run --quiet --script $W/scripts/sdlc.py status
    printf 'Seen, one per user is right.\n' > "$F/runs/tell.md"
    fac tell 008 --to D2
    python3 - "$F/decisions.md" <<'PY'
    import sys
    p=sys.argv[1]; L=open(p).read().split('\n')
    for i,l in enumerate(L):
        if l.startswith('- [ ] D1 '): L[i]=l.replace('[ ]','[x]',1)+' → decided: add a requirement: The archive page lists old drafts, and `test_archive` fails without.'
    open(p,'w').write('\n'.join(L))
    PY
    fac verdicts 008
    fac amend 008
    fac amend 008
    fac verdicts 008
    echo "--- decisions.md"; cat "$F/decisions.md"
    echo "--- spec.md"; cat "$F/spec.md"
    echo "--- stage test"
    sed -i '' 's/^stage: build/stage: test/' "$F/intent.md"
    printf 'DECISION: READY\n\nAll good.\n' > "$F/decision.md"
    fac ask 008
    echo "--- status at test"; uv run --quiet --script $W/scripts/sdlc.py status
    fac tell 008 --to D3
    echo "--- ledger"; cat "$R/.git/sdlc-factory-records.jsonl" | grep '"from"'
    EOF
    bash /private/tmp/bh378-land1/e2e.sh
Exit: 0
Output:
    ■ Problems: 0
        none ✅

    ■ Needs you: 1
        008  T2 test      75d  reopen-drafts                decision decisions intent plan spec  · touched 0m ago
                                  008 — Reopen saved drafts
                                  needs you: read finding D3  /sdlc-factory:decide 008
    --- factory tell 008 --to D3
    {
      "change": "008-reopen-drafts",
      "to": "D3",
      "refusals": [
        "008-reopen-drafts is at stage: test: tell writes to a run at stage: build; at stage: test the person answers through /sdlc-factory:decide"
      ]
    }
    [exit 1]
    --- ledger
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "missing", "sha256": "a5af845db724061414b415e3e5af08feacf70cb7e6b82e832d4469b17503d367"}
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "887f616a65d589b53c3648eda6d57671a536981a9975d8527ee2cf5032fa6a7f", "sha256": "e42ec01139e070ce1ff4e489705391321c0e986aacaa5619f109cbb41ddd59fc"}

### Call 7

Command:
    git diff 35a491814563b17d2339ebb7e936dd8940127331...HEAD -- docs/REFERENCE.md plugins/factory/README.md AGENTS.md plugins/factory/skills
Exit: 0
Output:
       approver's `## Reconsider the approach` section is filed as one of them, its question
       `reconsider the approach — <the section's first sentence>`: show the whole section with it.
    +- A `finding` item (`kind: finding`, what an agent told the person in `question`, its `reply` the
    +  report that raised it): it asks nothing of the build and stopped nothing, but no person has
    +  read it yet. Show its words and who raised it, and ask whether they have read it, as a look is
    +  asked: `seen`, or their own words on it, as text. A finding is never answered for them, and
    +  never by an agent; an answer to one sends nothing back to the build.

     When an item asks the person to approve something kept outside the repo (a design, a board, a
     document), the question also asks which version they approved, as text: one token with no spaces,
    @@ -132,7 +137,8 @@ On `change one`, ask which, ask that item again as in Step 1, and come back to t
     `- WHY:` lines under it left as they are. The answer is exactly `the assumed default, confirmed`
     when the person kept the default; the option's text when they chose an alternative (or, on a
     blocking line, the recommendation); and their own words, as they gave them, for anything typed.
    -A look's answer is `→ decided: seen`, or the words they gave for what they checked.
    +A look's answer is `→ decided: seen`, or the words they gave for what they checked; a finding's is
    +`→ decided: seen`, or the words they gave on it.
     A version the person gave goes after the answer as ` @ <version>` (`→ decided: approved @
     fig-v12`), so the builder is told to build from it and a build naming another is flagged; an answer
     they typed already ending ` @ <token>` is written as typed, and is read as versioned. The preview

### Call 8

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_sdlc.py tests/test_board.py tests/test_machine.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or shell_note or direction_part"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 77%]
    .....................                                                    [100%]
    93 passed in 55.13s

### Call 9

Command:
    bash /private/tmp/bh378-land1/e2e.sh
Exit: 0
Output:
    ■ Problems: 0
        none ✅

    ■ Needs you: 1
        008  T2 test      75d  reopen-drafts                decision decisions intent plan spec  · touched 0m ago
                                  008 — Reopen saved drafts
                                  needs you: read finding D3  /sdlc-factory:decide 008
    --- factory tell 008 --to D3
    {
      "change": "008-reopen-drafts",
      "to": "D3",
      "refusals": [
        "008-reopen-drafts is at stage: test: tell writes to a run at stage: build; at stage: test the person answers through /sdlc-factory:decide"
      ]
    }
    [exit 1]
    --- ledger
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "missing", "sha256": "a5af845db724061414b415e3e5af08feacf70cb7e6b82e832d4469b17503d367"}
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "887f616a65d589b53c3648eda6d57671a536981a9975d8527ee2cf5032fa6a7f", "sha256": "e42ec01139e070ce1ff4e489705391321c0e986aacaa5619f109cbb41ddd59fc"}

## Run 2

Session: 4ada881c-52e5-43d9-a268-4b2c6d70d235
Task: land-mend
Replaced: db3ded9331709e2f

### Call 1

Command:
    git log --oneline -3 && git diff --stat 35a491814563b17d2339ebb7e936dd8940127331...HEAD && ls .sdlc/work/378-mid-run-findings .sdlc/work/378-mid-run-findings/reviews/* .sdlc/work/378-mid-run-findings/build; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/378-mid-run-findings/reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/378-mid-run-findings/reviews/round-3:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    cpus=1

### Call 2

Command:
    ls -l /private/tmp/bh378-land1/
Exit: 0
Output:
    total 8
    -rw-r--r--@ 1 jafaeldon  wheel  2923 Dec 15 06:12 e2e.sh
    drwx------@ 3 jafaeldon  wheel    96 Dec 15 06:12 run.HLtM3y
    drwx------@ 3 jafaeldon  wheel    96 Dec 15 06:14 run.sdziqr

### Call 3

Command:
    bash /private/tmp/bh378-land1/e2e.sh
Exit: 0
Output:
    ■ Problems: 0
        none ✅

    ■ Needs you: 1
        008  T2 test      75d  reopen-drafts                decision decisions intent plan spec  · touched 0m ago
                                  008 — Reopen saved drafts
                                  needs you: read finding D3  /sdlc-factory:decide 008
    --- factory tell 008 --to D3
    {
      "change": "008-reopen-drafts",
      "to": "D3",
      "refusals": [
        "008-reopen-drafts is at stage: test: tell writes to a run at stage: build; at stage: test the person answers through /sdlc-factory:decide"
      ]
    }
    [exit 1]
    --- ledger
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "missing", "sha256": "a5af845db724061414b415e3e5af08feacf70cb7e6b82e832d4469b17503d367"}
    {"change": "008-reopen-drafts", "record": "decisions.md", "from": "887f616a65d589b53c3648eda6d57671a536981a9975d8527ee2cf5032fa6a7f", "sha256": "e42ec01139e070ce1ff4e489705391321c0e986aacaa5619f109cbb41ddd59fc"}

### Call 4

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q -n 1 tests/test_factory_decisions.py tests/test_factory_edits.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_sdlc.py tests/test_board.py tests/test_machine.py -k "tell or finding or amend or direction_told or told or persons_write or agent_session or shell_note or direction_part"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 77%]
    .....................                                                    [100%]
    93 passed in 24.88s

