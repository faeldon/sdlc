# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 25b2eea0-9c77-4cf5-add7-f830f59b15ff
Task: land-review

### Call 1

Command:
    ls .sdlc/work/367-base-from-main-checkout .sdlc/work/367-base-from-main-checkout/build .sdlc/work/367-base-from-main-checkout/reviews/* ; git log --oneline 89da0181b8bcfae44b2869ce4a9ebd0eaf473910..HEAD; git diff --stat 89da0181b8bcfae44b2869ce4a9ebd0eaf473910...HEAD
Exit: 0
Output:
     .sdlc/work/367-base-from-main-checkout/findings.md |  37 ++
     .sdlc/work/367-base-from-main-checkout/intent.md   |  66 +++
     .sdlc/work/367-base-from-main-checkout/notes.md    |  32 ++
     .../reviews/round-1/behaviour.md                   |  21 +
     .../reviews/round-1/code.md                        |  14 +
     .../reviews/round-1/docs.md                        |  20 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../367-base-from-main-checkout/runs/costs.jsonl   |   5 +
     .../367-base-from-main-checkout/runs/land-step.md  |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |   8 +
     .../runs/machine-waits.jsonl                       |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../work/367-base-from-main-checkout/runs/step.md  |   6 +
     plugins/factory/scripts/factory.py                 |   7 +-
     tests/test_land.py                                 |  52 ++
     26 files changed, 1279 insertions(+), 3 deletions(-)

### Call 2

Command:
    D=.sdlc/work/367-base-from-main-checkout; cat $D/intent.md $D/decision.md $D/notes.md $D/build/round-1.gate.md | head -250; ls $D/checks.md $D/decisions.md; git diff 89da0181b8bcfae44b2869ce4a9ebd0eaf473910...HEAD -- plugins tests
Exit: 0
Output:
    +
    +@needs_uv
    +def test_a_worktree_naming_its_own_base_still_gets_the_base_branchs_probe(
    +    tmp_path, monkeypatch
    +) -> None:
    +    """367: `land --by auto`'s recheck reads `[land] probe` from the main checkout's base branch,
    +    whatever branch the change's own uncommitted config names."""
    +    root = _repo(tmp_path)
    +    tree = _ready(root, "refused", "refused's")
    +    monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
    +    _probe_main(root, f"[land]\nprobe = '{SPLIT_PROBE}'\n")
    +    _names_itself_base(tree)
    +    _resnap(tree)  # the edit as reviewed: the probe alone is left to refuse it
    +    readiness = factory.landing._land_readiness(tree, _folder(tree), "auto")
    +    assert 'the host\'s probe refuses it: "table empty"' in readiness["refusal"]
    +
    +
     def test_the_landing_shows_the_probe_and_its_clause() -> None:
         """365 R9: a change with a probe signal gets a `Host's probe:` line in what the dialog shows,
         and the question its clause, after the cases' clauses; neither appears without one."""

### Call 3

Command:
    D=.sdlc/work/367-base-from-main-checkout; cat $D/reviews/round-1/behaviour.md; cat $D/build/land-1.gate.md | head -40; cat $D/findings.md
Exit: 0
Output:
    > `## Evidence` section: each command on a `$ ` line, then the tail of its output.

    ## F1. [nit] [correctness] the open item says a worktree's config could shrink the context docs ship checks, but ship takes `context` from `preflight`, which already passes the main checkout's trunk to `_context_report()`.

    .sdlc/work/367-base-from-main-checkout/notes.md:28: the open item says a worktree's config could shrink the context docs ship checks, but ship takes `context` from `preflight`, which already passes the main checkout's trunk to `_context_rep

    Evidence: .sdlc/work/367-base-from-main-checkout/notes.md:28
    Class: code review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

    ## F2. [pre-existing] [correctness] `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given.

    scripts/sdlc.py:12135: `cmd_context()` takes its default base from `load_config(root)`, which reads the config of whatever checkout it is given. From a change's worktree, the change's own `[git] base` picks what the context-doc list is diff

    Evidence: scripts/sdlc.py:12135
    Class: behaviour review, round 1
    Disposition: recorded
    By: behaviour

### Call 4

Command:
    S=$(mktemp -d) && echo "$S" && cd "$S" && mkdir old && git -C <path-to-clone>/.claude/worktrees/367-base-from-main-checkout archive 89da0181b8bcfae44b2869ce4a9ebd0eaf473910 plugins/factory scripts templates | tar -x -C old && git init -q -b main repo && cd repo && mkdir .sdlc && printf '[review]\nsensitive = ["src/"]\n' > .sdlc/config.toml && printf '[land]\nauto = true\nbatch = 4\n' > .sdlc/factory.toml && git add -A && git commit -qm init && git worktree add -q -b own .claude/worktrees/own && cd .claude/worktrees/own && printf '[land]\nauto = false\nbatch = 1\n' > .sdlc/factory.toml && git commit -qam loosen && printf '[git]\nbase = "own"\n' > .sdlc/config.toml && git -C "$S/repo" show main:.sdlc/factory.toml
Exit: 0
Output:
    <tmp>/tmp.CgYUGqlSoW
    [land]
    auto = true
    batch = 4
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 5

Command:
    cd <tmp>/tmp.CgYUGqlSoW/repo/.claude/worktrees/own && uv run --quiet --script <tmp>/tmp.CgYUGqlSoW/old/plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "timeout": 60,
        "fixture": null
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 6

Command:
    cd <tmp>/tmp.CgYUGqlSoW/repo/.claude/worktrees/own && uv run --quiet --script <path-to-clone>/.claude/worktrees/367-base-from-main-checkout/plugins/factory/scripts/factory.py config
Exit: 0
Output:
        "timeout": 60,
        "fixture": null
      },
      "gate_jobs": 1,
      "machine": {
        "slots": 10,
        "gate_jobs": 1,
        "gate_weight": 7
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": []
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/367-base-from-main-checkout

### Call 7

Command:
    uv run --group dev pytest -q tests/test_land.py -k "never_picks_the_base_branch or naming_its_own_base_still"
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed, 234 deselected in 1.43s

### Call 8

Command:
    grep -n "def main_checkout" -A30 plugins/factory/scripts/factory.py; grep -rn "_base(" plugins/factory/scripts/*.py | wc -l; git status --short | head
Exit: 0
Output:
    9486-    for line in lines:
    9487-        m = ENTRY_RE.match(line)
    9488-        if m:
    9489-            inside = m.group(1) == seed
    9490-        elif inside and ENTRY_END_RE.match(line):
    9491-            inside = False
    9492-        if inside:
    9493-            out.append(line)
    9494-    return "\n".join(out).strip() + "\n"
    9495-
    9496-
    9497-def entry_fields(text: str) -> dict:
    9498-    """An entry's `kind` (its tag), `closes` (its `Issue:` numbers, None when a line isn't `#N`)
    9499-    and `origin` (`host` only on `Origin: host`), read from `entry_text()`'s text."""
          51
     M .sdlc/work/367-base-from-main-checkout/runs/land-step.md
     M .sdlc/work/367-base-from-main-checkout/runs/land-times.jsonl
     M .sdlc/work/367-base-from-main-checkout/runs/machine-use.jsonl
     M .sdlc/work/367-base-from-main-checkout/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/367-base-from-main-checkout/build/land-1.gate.md

