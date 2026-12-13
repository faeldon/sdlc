# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 68dfe31c-ef72-4f8d-8e12-65f00af3bdc4
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe; git status --short; git log --oneline -8; ls .sdlc/work/365-land-probe .sdlc/work/365-land-probe/build .sdlc/work/365-land-probe/reviews/*; echo CPUS=$SDLC_CPUS
Exit: 0
Output:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/365-land-probe/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md

    .sdlc/work/365-land-probe/reviews/round-2:
    security.md
    CPUS=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe/.sdlc/work/365-land-probe; cat intent.md spec.md; cat build/round-2.gate.md build/round-2.md build/round-2.files; cat reviews/round-1/*.md reviews/round-2/security.md; cat runs/decisions* decisions.md checks.md 2>/dev/null; ls runs
Exit: 0
Output:
    (`gate <NNN> --land`, the base branch's `[commands] check` at the train's tip), after the train has
    committed, stacked and spent a full gate, then bisected to the change at fault and ejected it
    (issue #361).

    `land-check` already reads each change before the question and raises signals the person weighs
    (`land_signals()` in `plugins/factory/scripts/landing.py`), and it already runs one host command
    read-only, the base branch's `[cases] scope`, from a fresh checkout of the base branch. But a host
    has no way to tell it "this change can't pass here yet" before the train begins. The plugin can't
    know what data a host's test needs: only the host can say.

    ## Outcome

    - A host can declare, in its base branch's config, a check `land-check` runs for each change in
      the batch before the question, read-only and offline by the host's contract, as `[cases] scope`
      is; its answer for a change is a signal the landing's question shows, with the host's words for
      why, before any commit or gate.
    - A change the host's check refuses is never landed without the person seeing why: the question
      shows the signal, and the batch can leave it out.
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe; ls /tmp/probe365.* 2>/dev/null; cat /tmp/probe365.*/e2e.sh /tmp/probe365.*/base.sh 2>/dev/null; grep -n "def run_probe" -A75 plugins/factory/scripts/landing.py; grep -n "def main_checkout\|def main_root\|def _base(\|def _base_factory\|def _land(" -A18 plugins/factory/scripts/factory.py
Exit: 0
Output:
    --
    9068:def main_checkout(root: Path) -> Path:
    9069-    """The repo's main checkout, the first git lists, from any of its checkouts."""
    9070-    found = _all_checkouts(root)
    9071-    return found[0] if found else root
    9072-
    9073-
    9074-def seed_folder(main: Path, seed: str) -> Path:
    9075-    """Where seed `seed`'s private drafts live until the yes: `.sdlc/reports/seeds/<id>/`."""
    9076-    return main / SEEDS / seed
    9077-
    9078-
    9079-def entry_text(main: Path, seed: str) -> str:
    9080-    """The register entry for `seed`, its heading and its lines, from the main checkout. A copy of
    9081-    autopilot's `seed_text()`, pinned by a test."""
    9082-    path = main / INBOX
    9083-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    9084-    out, inside = [], False
    9085-    for line in lines:
    9086-        m = ENTRY_RE.match(line)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/365-land-probe; grep -n "_land_readiness\|def land_signals\|def cmd_land_check\|probe" plugins/factory/scripts/landing.py | head -60; grep -n "def _probed" -B5 -A50 tests/test_land.py; grep -n "def test.*probe" tests/test_land.py; sed -n 285,305p AGENTS.md; git diff --stat
Exit: 0
Output:
    breaks one fails the gate, not a paid run.
    CONTRIBUTING.md, *The skills' cases*.

    **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
     AGENTS.md                            |  12 +-
     docs/REFERENCE.md                    |  11 +-
     plugins/factory/README.md            |  25 +-
     plugins/factory/scripts/autopilot.py |  11 +-
     plugins/factory/scripts/factory.py   |  16 +-
     plugins/factory/scripts/landing.py   | 215 +++++++++++++++++-
     plugins/factory/skills/land/SKILL.md |  10 +-
     tests/test_autopilot.py              |  30 ++-
     tests/test_factory_docs.py           |  12 +
     tests/test_factory_loop.py           |   2 +-
     tests/test_land.py                   | 429 +++++++++++++++++++++++++++++++++++
     tests/test_modules.py                |  12 +-
     tests/test_skills.py                 |  14 ++
     tests/test_train.py                  |  15 +-
     tests/test_windows.py                |  24 ++
     15 files changed, 796 insertions(+), 42 deletions(-)

### Call 5

Command:
    S=$(mktemp -d /tmp/probe365b.XXXXXX) && cp /tmp/probe365.0Uuk0H/e2e.sh /tmp/probe365.0Uuk0H/base.sh "$S"/ && echo "$S"
Exit: 0
Output:
    /tmp/probe365b.3GMCEr

### Call 6

Command:
    sh /tmp/probe365b.3GMCEr/e2e.sh <path-to-clone>/.claude/worktrees/365-land-probe
Exit: 0
Output:
     warnings []
    === land --by auto
    {
      "change": "001-refused",
      "state": "refused",
      "refusals": [
        "the gate is the person's: no snapshot of its last review; the host's probe refuses it: \"table empty for widget-x\""
      ],
      "filed_nits": []
    }
    exit 1
    === change sets [git] base to its own branch
    === own [git] base (001-refused)
    batch ['001-refused', '002-plain'] excluded [] clear False
      001-refused probe= the host's probe refuses it: "table empty for widget-x" | kinds ['unreviewed', 'probe']
      002-plain probe= None | kinds ['unreviewed']
     question has clause: True
     shown: ['  Host\'s probe: the host\'s probe refuses it: "table empty for widget-x"']
     warnings []
    sdlc-cases dirs before        0 after        0

### Call 7

Command:
    sh /tmp/probe365b.3GMCEr/base.sh <path-to-clone>/.claude/worktrees/365-land-probe
Exit: 0
Output:
    === change edits probe.sh only
    001-refused the host's probe refuses it: "answered by the script on main" ['unreviewed', 'probe']
    === change also names its own branch as [git] base
    001-refused the host's probe refuses it: "answered by the script on main" ['unreviewed', 'probe']

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py -k probe
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................                                 [100%]
    40 passed in 24.93s

