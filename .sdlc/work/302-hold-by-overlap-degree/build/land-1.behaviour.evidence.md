# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 86feff80-9933-40a3-8cd9-6f94b3930b28
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/302-hold-by-overlap-degree; ls -R .sdlc/work/302-hold-by-overlap-degree; git log --oneline -5; git diff --stat 57d2a31f55aaf6a774b7331f52aa6421f7697206...HEAD
Exit: 0
Output:
     .../302-hold-by-overlap-degree/runs/costs.jsonl    |   14 +
     .sdlc/work/302-hold-by-overlap-degree/runs/held.md |    2 +
     .../302-hold-by-overlap-degree/runs/land-step.md   |    6 +
     .../302-hold-by-overlap-degree/runs/mend-causes    |    1 +
     .sdlc/work/302-hold-by-overlap-degree/runs/mended  |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../302-hold-by-overlap-degree/runs/spec-draft.md  |  133 +++
     .../runs/spec-questions.md                         |   13 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/302-hold-by-overlap-degree/runs/step.md |    6 +
     .sdlc/work/302-hold-by-overlap-degree/spec.md      |  133 +++
     plugins/factory/README.md                          |    9 +-
     plugins/factory/scripts/factory.py                 |  330 +++++-
     plugins/factory/skills/build/SKILL.md              |   31 +-
     tests/test_factory.py                              |  406 ++++++-
     tests/test_factory_seed.py                         |    8 +-
     46 files changed, 3842 insertions(+), 45 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/302-hold-by-overlap-degree; git diff 57d2a31f55aaf6a774b7331f52aa6421f7697206...HEAD -- plugins
Exit: 0
Output:
    @@ -387,11 +393,14 @@ sound; the person comes back to it with `/sdlc-factory:build`, `/sdlc-factory:sp

     A typed `yes, <words>` to it is a yes with the person's direction for the builder.

    -**With a `hold`**, the question opens by naming what the change waits on, and its first answer is
    -`hold.answer` (`yes, hold until 288 and 290 land`), with `yes` second. That answer, chosen or
    -typed, is the hold, never a `yes, <words>` direction: run Step 3's hold, and nothing after it. An
    -answer in `hold.typed` is left out of the dialog, and is still taken when typed in Other.
    -`hold.answer` is a yes option and carries the same preview as `yes`. A seed's `hold_only` question
    +**With a `hold`**, the question opens by naming what the change waits on. With `hold.first` true
    +(a `depends_on:` wait, or one in the same code), its first answer is `hold.answer` (`yes, hold
    +until 288 and 290 land`), with `yes` second. With `hold.first` false, its answers are the
    +question's as printed, `yes` first: `hold.answer` is no option, and sits on `hold.typed`. That
    +answer, chosen or typed, is the hold, never a `yes, <words>` direction: run Step 3's hold, and
    +nothing after it. An answer in `hold.typed` is left out of the dialog, and is still taken when
    +typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    +`yes`. A seed's `hold_only` question
     has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
     `change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/302-hold-by-overlap-degree; ls .sdlc/work/302-hold-by-overlap-degree/checks.md; grep -n "^def _host\b\|^def _open\b\|^def _host(\|^def _open(\|^def _factory\|^def _start\|^FACTORY\b\|^def run(\|^def _run(\|test_a_hold_is_offered_only\|test_a_small_overlap_asks\|^def _git\b" -A30 tests/test_factory.py | head -170
Exit: 0
Output:
    762-    plain = factory.build_question(out, None, [])
    763-    assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
    764-    assert out["question"].endswith(plain), out["question"]
    765-    measure = factory.wait_text(wait)
    766-    assert out["question"].startswith(
    767-        f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
    768-        "same code: the landing train absorbs that. Typed, `yes, hold until 288 land` holds it "
    769-        "instead: the hold sets 288 on its depends_on: and starts no agent. "
    770-    ), out["question"]
    771-    assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]
    772-
    773-    seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
    774-    question, hold = factory.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
    775-    assert _answers(question) == _answers(seed_plain) and _answers(question)[0] == "yes"
    776-    assert hold["typed"] == [hold["answer"]] and hold["first"] is False, hold
    777-    assert "the hold still opens the change" in question, question
    778-    draft = INTENT.format(id="NNN", slug="keep-drafts", tier=1, stage="plan", depends="",
    779-                          problem="Keep them.")  # fmt: skip
    780-    preview = factory.seed_preview(draft, None, _seed_start(1), None, waits=[wait])
    781-    assert preview.startswith(f"Waits on: 288-open-one ({measure})\n"), preview

### Call 4

Command:
    S=$(mktemp -d /tmp/b302land.XXXXXX); echo $S
    cat > $S/e2e.sh <<'EOF'
    #!/bin/bash
    # usage: e2e.sh SCRATCH SOURCE CASE
    set -e
    S=$1; SRC=$2; C=$3; R=$S/$C
    git clone -q --no-hardlinks "$SRC" $R
    cd $R
    git checkout -q -B main 57d2a31f55aaf6a774b7331f52aa6421f7697206
    git config user.name t; git config user.email t@example.invalid
    mk() { # name problem depends
      git worktree add -q -b $1 .claude/worktrees/$1 main
      local f=.claude/worktrees/$1/.sdlc/work/$1; mkdir -p $f
      printf -- '---\nid: %s\nslug: %s\ntier: 1\nimpact: patch\nstage: %s\ncreated: 2026-12-07\nupdated: 2026-12-07\n%s---\n\n# %s — Test change\n\n## Problem\n\n%s\n\n## Outcome\n\n- It works.\n\n## Approach\n\nEdit it.\n' "${1%%-*}" "${1#*-}" "$4" "$3" "${1%%-*}" "$2" > $f/intent.md
      git -C .claude/worktrees/$1 add -A; git -C .claude/worktrees/$1 commit -q -m "wip $1"
    }
    edit() { # change file after-line-regex
      python3 -I - "$R/.claude/worktrees/$1/$2" "$3" <<'PY'
    import sys,re
    p,pat=sys.argv[1:]
    l=open(p).read().split("\n")
    i=next(i for i,x in enumerate(l) if re.match(pat,x))
    while not l[i].rstrip().endswith(":") and l[i].startswith(("def ","    ",")")): i+=1
    l.insert(i+1,"    _scratch = 1")
    open(p,"w").write("\n".join(l))
    PY
    }
    F=plugins/factory/scripts/factory.py
    dep=""
    case $C in
     list) T="Heat files: \`plugins/factory/scripts/evidence.py\`." ;;
     other|same|mixed) T="Change \`named_paths()\` in \`$F\`." ;;
     rewrap) T="Edit *What to run* in \`plugins/factory/agents/reviewer-behaviour.md\`." ;;
     dep) T="Nothing named."; dep=$'depends_on: [988]\n' ;;
    esac
    mk 988-open-one "Real prose." "" build
    case $C in
     list) edit 988-open-one plugins/factory/scripts/evidence.py '^def evidence_problems' ;;
     other) edit 988-open-one $F '^def wait_lines' ;;
     same|mixed) edit 988-open-one $F '^def named_paths' ;;
     rewrap) python3 -I - .claude/worktrees/988-open-one/plugins/factory/agents/reviewer-behaviour.md <<'PY'
    import sys,textwrap
    p=sys.argv[1]; s=open(p).read()
    a=s.index("## What to run"); b=s.index("\n## ",a+5)
    body=s[a:b]
    open(p,"w").write(s[:a]+body.replace(" the ","\nthe ")+s[b:])
    PY
     ;;
    esac
    if [ $C = mixed ]; then
      mk 989-open-two "Real prose." "" build
      edit 989-open-two $F '^def wait_lines'
    fi
    mk 008-reopen-drafts "$T" "$dep" plan
    cd .claude/worktrees/008-reopen-drafts
    uv run --quiet --script "$SRC/plugins/factory/scripts/factory.py" start 008 --for build > $S/$C.json || echo "exit $?"
    python3 -I -c '
    import json,sys
    d=json.load(open(sys.argv[1]))
    print("refusals",d.get("refusals")); print("hold",d.get("hold")); print("Q",d.get("question"))
    print("\n".join(x for x in (d.get("preview") or "").split("\n") if x.startswith("Waits on:")))
    ' $S/$C.json
    echo "status:"; git status --short
    EOF
    for c in list other same rewrap dep mixed; do echo "=== $c"; bash $S/e2e.sh $S "$PWD" $c; done
Exit: 0
Output:
    status:
    === rewrap
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': ['yes, hold until 988 land'], 'first': False}
    Q 008-reopen-drafts overlaps 988-open-one (edits plugins/factory/agents/reviewer-behaviour.md: plugins/factory/agents/reviewer-behaviour.md +13 -4 of 108 lines, layout only), not yet closed, but not in the same code: the landing train absor
    Waits on: 988-open-one (edits plugins/factory/agents/reviewer-behaviour.md: plugins/factory/agents/reviewer-behaviour.md +13 -4 of 108 lines, layout only)
    status:
    === dep
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    Q 008-reopen-drafts waits on 988-open-one (depends_on), not yet closed: the hold sets 988 on its depends_on: and starts no agent. Or run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh ru
    Waits on: 988-open-one (depends_on)
    status:
    === mixed
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    Q 008-reopen-drafts waits on 988-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths), not yet closed: the hold sets 988 on its depends_on: and starts no agent.
    Waits on: 988-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths)
    Waits on: 989-open-two (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, names named_paths, untouched)
    status:

### Call 5

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py tests/test_factory_seed.py tests/test_train.py -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 69%]
    ........................................................................ [ 92%]
    ....................
    Command did not complete within its 600s timeout and was moved to the background (ID: be8es5l2n). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-302-hold-by-overlap-degree/86fef

### Call 6

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/302-hold-by-overlap-degree/runs/land-step.md
     M .sdlc/work/302-hold-by-overlap-degree/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/302-hold-by-overlap-degree/build/land-1.gate.md
    ?? .sdlc/work/302-hold-by-overlap-degree/runs/land-times.jsonl

### Call 7

Command:
    O=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-302-hold-by-overlap-degree/86feff80-9933-40a3-8cd9-6f94b3930b28/tasks/be8es5l2n.output; for i in $(seq 115); do grep -qE "passed|failed" $O && break; sleep 5; done; tail -15 $O
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 23%]
    ........................................................................ [ 46%]
    ........................................................................ [ 69%]
    ........................................................................ [ 92%]
    .......................s                                                 [100%]
    311 passed, 1 skipped in 695.23s (0:11:35)

    [exited with code 0]

### Call 8

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py -k "wait or hold or symbol or overlap" -n 4
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 18.64s

### Call 9

Command:
    for c in list other same rewrap dep mixed; do echo "=== $c"; bash /tmp/b302land.pbUAbv/e2e.sh /tmp/b302land.pbUAbv/final "$PWD" $c | cut -c1-420; done
Exit: 0
Output:
    status:
    === rewrap
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': ['yes, hold until 988 land'], 'first': False}
    Q 008-reopen-drafts overlaps 988-open-one (edits plugins/factory/agents/reviewer-behaviour.md: plugins/factory/agents/reviewer-behaviour.md +13 -4 of 108 lines, layout only), not yet closed, but not in the same code: the landing train absor
    Waits on: 988-open-one (edits plugins/factory/agents/reviewer-behaviour.md: plugins/factory/agents/reviewer-behaviour.md +13 -4 of 108 lines, layout only)
    status:
    === dep
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    Q 008-reopen-drafts waits on 988-open-one (depends_on), not yet closed: the hold sets 988 on its depends_on: and starts no agent. Or run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh ru
    Waits on: 988-open-one (depends_on)
    status:
    === mixed
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    Q 008-reopen-drafts waits on 988-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths), not yet closed: the hold sets 988 on its depends_on: and starts no agent.
    Waits on: 988-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths)
    Waits on: 989-open-two (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, names named_paths, untouched)
    status:

### Call 10

Command:
    for c in list other same rewrap dep mixed; do echo "=== $c"; bash /tmp/b302land.pbUAbv/e2e.sh /tmp/b302land.pbUAbv/cited "$PWD" $c; done
Exit: 0
Output:
    status:
    === rewrap
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': ['yes, hold until 988 land'], 'first': False}
    Q 008-reopen-drafts overlaps 988-open-one (edits plugins/factory/agents/reviewer-behaviour.md: plugins/factory/agents/reviewer-behaviour.md +13 -4 of 108 lines, layout only), not yet closed, but not in the same code: the landing train absor
    Waits on: 988-open-one (edits plugins/factory/agents/reviewer-behaviour.md: plugins/factory/agents/reviewer-behaviour.md +13 -4 of 108 lines, layout only)
    status:
    === dep
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    Q 008-reopen-drafts waits on 988-open-one (depends_on), not yet closed: the hold sets 988 on its depends_on: and starts no agent. Or run the factory on 008-reopen-drafts: the builder plans and builds it, the base branch's gate ./check.sh ru
    Waits on: 988-open-one (depends_on)
    status:
    === mixed
    refusals []
    hold {'on': ['988'], 'answer': 'yes, hold until 988 land', 'typed': [], 'first': True}
    Q 008-reopen-drafts waits on 988-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths), not yet closed: the hold sets 988 on its depends_on: and starts no agent.
    Waits on: 988-open-one (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, same code: named_paths)
    Waits on: 989-open-two (edits plugins/factory/scripts/factory.py: plugins/factory/scripts/factory.py +1 -0 of 9512 lines, names named_paths, untouched)
    status:

