# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7924c87f-28f1-478e-8361-8fa866ed35eb
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; ls .sdlc/work/513-autopilot-takes-scoped-seeds .sdlc/work/513-autopilot-takes-scoped-seeds/build .sdlc/work/513-autopilot-takes-scoped-seeds/reviews/*; git diff --stat e31cff2cbf7f4c6d47879610c3742db49f527375...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     .../runs/reviewer-docs.sessions                    |    1 +
     .../runs/reviewer-security.sessions                |    1 +
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    7 +
     .../runs/spec-draft.md                             |  164 ++
     .../runs/spec-questions.md                         |   19 +
     .../runs/spec-writer.sessions                      |    1 +
     .../513-autopilot-takes-scoped-seeds/runs/step.md  |    6 +
     .../work/513-autopilot-takes-scoped-seeds/spec.md  |  164 ++
     AGENTS.md                                          |   18 +-
     plugins/factory/README.md                          |   27 +-
     plugins/factory/agents/autopilot-planner.md        |    7 +
     plugins/factory/prompts/autopilot.md               |    2 +-
     plugins/factory/scripts/autopilot.py               |  311 +++-
     plugins/factory/scripts/factory.py                 |    6 +-
     plugins/factory/skills/autopilot/SKILL.md          |   65 +-
     tests/prompts/autopilot-wave.txt                   |    2 +-
     tests/test_autopilot.py                            |  467 +++++-
     50 files changed, 3960 insertions(+), 80 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/.sdlc/work/513-autopilot-takes-scoped-seeds; cat spec.md
Exit: 0
Output:
    - **Let the planner rank on its own.** The planner runs after the yes, unseen, and never heard the instruction. The person wants the ranking from the session that heard it, approved before the run.
    - **The subtraction: drop the `ready`/`decide` split from `candidates()`, so autopilot takes every seed.** The split is what keeps an unattended run from building what nobody judged worth building. It stays right for a run with no named see
    - **Pass the ranking on the command line** (`--rank <id>:<priority>`). The whys are free text, and the intent's constraint keeps free text off command lines. A file hashed into the preview is the pattern the seed path already uses for its d
    - **Have `--preview` write the hash to a file, as the seed path's `shown` does.** `--preview` is pinned to write nothing (`test_autopilot_preview_writes_nothing`). The hash goes back through `--begin --ranking`, a hex digest, so the preview
    - **Grant `Write` in the autopilot skill's `allowed-tools`.** A grant writes any file with no prompt, in the one skill whose yes starts unattended work. 216 R7's test pins its absence. A permission prompt for one file, at the keyboard befor
    - **A ranking only for the unranked seeds, placed among the rest by `next_up`'s order.** The intent's Outcome asks for "an order across the run's candidates". One order for the whole run is what the person approves and what the planner foll
    - **`low` means "only if there is room", enforced by the script.** That would be a second rule beside the order, and the order already puts `low` seeds last. It is left to the person as open question 3.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the whole suite, and `claude plugin validate --strict`. The new and changed tests of R1–R16 are among those collected. A run that collects none of them is a failure.
    - `uv run --group dev pytest tests/test_autopilot.py tests/test_skills.py -q` passes. Healthy output lists no failure and no error, and `test_autopilot_grants_no_other_skills_writes` and `test_only_autopilot_names_by_autopilot` pass unedite
    - Each `checks.md` section of R17 exits 0 through `factory.py accept`.
    - **The person's:**
      - In a session on this checkout (`claude --plugin-dir <path-to-clone>`), run `/sdlc-factory:autopilot` with `--seeds` naming two or more unranked ideas, and a goal. Check four things:
        - The first preview says a ranking is needed and asks nothing.
        - The session drafts the ranking and the harness asks to allow the write.
        - The second preview's `shown` holds the ranking right after the goal, and the dialog offers `yes`, `change the ranking` and `no`.
        - `change the ranking` approves nothing and comes back with the ranking changed.
      - Then answer `no`. Nothing is written but the ranking file. An overnight run under a ranking is a paid run and the person's alone. Its `summary.md` should hold a `## Ranking` section, and `git diff` on `.sdlc/work/inbox.md` should be emp

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/.sdlc/work/513-autopilot-takes-scoped-seeds; cat checks.md decisions.md; cat build/round-1.gate.md; cat reviews/round-1/behaviour.md
Exit: 0
Output:
    The change's own tests pass. The preview command you named returned zero candidates, because seed 2026-12-21-8 is this change's own seed and isn't a candidate here. I couldn't confirm that reason by running anything. I didn't run a ranked p

    ## Notes

    - **Preview run.** `autopilot --preview --seeds 2026-12-21-8` printed valid JSON: a `ranking` block with `needed: false` and `lines: []`, `question: null`, and `candidates: []`. The seed is in `.sdlc/work/inbox.md`, so I think an open chang
    - **Pytest run.** `tests/test_autopilot.py` with `-k "ranking or unranked or named or summary or preview or begin"` ran 55 tests, all passed. These are the tests for R1–R16: candidates, ranking read, preview shown, begin refusals, planner o
    - **Gate.** `build/round-1.gate.md` records PASS for `./check.sh --round`, exit 0, tree unchanged. I did not rerun the gate.
    - **checks.md.** I read each section and didn't run any of them. I only searched the target files for the strings each one tests.
      - `planner-reads-the-ranking`: I expect it to pass. `autopilot-planner.md` holds "in the order the person approved", "only with a WAITS or LEAVE line saying why" and "out of the approved order" once whitespace is collapsed.
      - `readme-autopilot-takes-named-seeds`: I expect it to pass. The factory README names `autopilot-ranking.md`. I did not check its other three strings.
      - `agents-md-ninth-write`: I expect it to pass. AGENTS.md has "Nine, each a named exception". I did not check its other two strings.
    - **Not run.** I didn't run the hand-built end-to-end case, with a `decide` seed and a ranking file written by hand, through `--preview` and `--begin`.

    ## Evidence

    ```
    $ uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8
    $ uv run --group dev pytest tests/test_autopilot.py -q -n 1 -k "ranking or unranked or named or summary or preview or begin"
    ```

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; cat .sdlc/work/513-autopilot-takes-scoped-seeds/build/land-accept.md .sdlc/work/513-autopilot-takes-scoped-seeds/runs/land-step.md .sdlc/work/513-autopilot-takes-scoped-seeds/runs/step.md; git log --oneline -8; git status --short | head; cat plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --run
    ```

    Say that autopilot is running, its bounds, that `/sdlc-factory:autopilot` again shows where it
    stands and offers to stop it, and that its summary will be at
    `.sdlc/reports/autopilot/<id>/summary.md`. When the loop exits, read its JSON (`reason`, `goal`,
    `ranking`, `landed`, `in_flight`, `held`, `left`, `calls`, `debt`, `risk`, `register`, `usd`,
    `hours`, `summary`) and report it: why it ended, the goal, the ranking it ran under, what landed, what is held and why, each seed left
    for the person as already fixed or wrong, each budget against its limit, whether the register grew
    faster than the run drained it, and where the summary and `escalations.md` are. Say plainly that every call in them was autopilot's, for the person to
    review, and that a call they disagree with is fixed forward.

    ## Out of scope

    - Approving anything but this one run: no other skill's WAIT, no standing permission.
    - Running any step of the loop in this session: the script runs every step, each as its own
      process, and this session only starts it, shows where it stands and stops it.
    - Writing or editing the run's records, a change's ledger or its summary.

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; git diff e31cff2cbf7f4c6d47879610c3742db49f527375...HEAD -- plugins/factory/scripts plugins/factory/README.md plugins/factory/agents plugins/factory/prompts AGENTS.md; grep -n "def _change\|def _on_main\|def fake_sdlc\|^ITEMS\|def _project\|def auto_project\|def project" -A3 tests/test_autopilot.py | head -80
Exit: 0
Output:
    -**Writes before a WAIT.** Eight, each a named exception to confirm-before-writing: ship's `base` and
    +**Writes before a WAIT.** Nine, each a named exception to confirm-before-writing: ship's `base` and
     `resolve`, which move only the change's own branch and print the undo; the factory's `fresh`, which
     is those two, run through `sdlc.py` by its build and spec skills before the spec-writer drafts, and
     leaves the worktree as it found it on a conflict; ship's `findings.md`, which decides nothing; the
    @@ -140,9 +140,13 @@ that changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the facto
     `start --for build` on an approving hold that doesn't start for a reason other than still waiting
     on its changes (`only_waiting()`), which adds `RELEASED:` to the change's `runs/held.md`,
     vouched, before the build question: it only takes the earlier yes away, and never under autopilot
    -(`cmd_start()`, `spend_hold()`). Never a stash (the stack is shared
    -across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    -first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.
    +(`cmd_start()`, `spend_hold()`). And autopilot's ranking, `.sdlc/reports/autopilot-ranking.md`
    +in the main checkout (`RANKING_FILE`), which the skill's session drafts and writes before the
    +question: ignored by the `.gitignore` any factory step leaves in `.sdlc/reports/`, it decides
    +nothing until `--begin` takes it, only by the hash `--preview` showed, and removes it
    +(`read_ranking()`, `begin_ranking()`, 513). Never a stash (the stack is shared across worktrees),
    ...
    </persisted-output>

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; git diff e31cff2cbf7f4c6d47879610c3742db49f527375...HEAD -- plugins/factory/scripts
Exit: 0
Output:
    diff --git a/plugins/factory/scripts/factory.py b/plugins/factory/scripts/factory.py
    index 5dd36aa2..7666848d 100644
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@ -13422,11 +13422,13 @@ autopilot = _load_autopilot()
         arg("--hours", type=float, help="the hours it may run"),
         arg("--level", type=int, choices=(1, 2), help="the highest tier it opens (default 2)"),
         arg("--goal", help="the run's goal: G<n> or M<n> of the direction doc, theme:<name>, or text"),
    +    arg("--ranking", metavar="SHA", help="--begin: the hash of the ranking --preview showed"),
     )
     def cli_autopilot(root: Path, args) -> int:
         return autopilot.cmd_autopilot(
    -        root, args.mode, args.seeds, args.themes, args.usd, args.hours, args.level, args.goal
    -    )
    +        root, args.mode, args.seeds, args.themes, args.usd, args.hours, args.level, args.goal,
    +        ranking=args.ranking,
    +    )  # fmt: skip


     @command(

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; grep -n "^def \|^ITEMS\|^@pytest.fixture" tests/test_autopilot.py | head -60; grep -n "def next_up" -A60 scripts/sdlc.py | grep -n "decide\|ready" | head
Exit: 0
Output:
    1004:def test_begin_fixes_the_ranking_and_removes_its_file(tmp_path, capsys, fake_sdlc, no_env) -> None:
    1019:def test_autopilot_config_is_read_from_the_base_branch(tmp_path, capsys, fake_sdlc, no_env) -> None:
    1042:def test_a_retired_risk_weight_is_a_warning(tmp_path, fake_sdlc, no_env) -> None:
    1056:def test_autopilot_never_runs_a_patch_round(tmp_path, capsys, monkeypatch, as_the_person) -> None:
    1098:def test_default_guards_hold_the_sensitive_paths(tmp_path, fake_sdlc, no_env) -> None:
    1120:def test_new_agents_have_no_write() -> None:
    1161:def _draft(slug: str, tier: int = 1, depends: str = "") -> str:
    1169:def _quiet(fn, *args, **kwargs) -> tuple[int, dict | None, str]:
    1182:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    1301:def _plan_reply(brief: str, wave: list[str], leave: dict | None = None) -> str:
    1317:def _begin(root: Path, capsys, usd: float = 50.0, **kw) -> dict:
    1334:def _loop(root: Path, capsys) -> tuple[int, dict]:
    1338:def test_autopilot_end_to_end(tmp_path, capsys, monkeypatch) -> None:
    1377:def test_a_ranked_run_leaves_the_register_as_it_was(tmp_path, capsys, monkeypatch) -> None:
    1407:def test_the_autopilot_loop_runs_with_no_memo(tmp_path, capsys, monkeypatch) -> None:
    1431:def test_a_change_waits_for_what_it_depends_on(tmp_path, capsys, monkeypatch) -> None:
    1454:def test_planner_reply_is_checked_by_the_script(tmp_path, capsys, monkeypatch) -> None:
    1484:def test_opened_intent_says_autopilot_opened_it(tmp_path, capsys, monkeypatch) -> None:
    30:10611-    every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
    35:10616-    ready = [e for e in every if entry_priority(e) not in ("high", "low")]

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; sed -n '/^ENABLED/,+12p' tests/test_autopilot.py; sed -n 1182,1300p tests/test_autopilot.py; grep -n "def inbox_entries" -B2 -A20 scripts/sdlc.py | head -40; head -30 .sdlc/work/inbox.md
Exit: 0
Output:
    ## [2026-12-20-17] [idea] Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer

    `/sdlc-factory:spec` hasn't run here for three retrospective windows, and none of the five host repos read shows a run of it: every Tier 2 change got its spec through `/sdlc-factory:build`'s spec-writer, and a spec written without a build i

    What a build can't do yet is change the spec it builds to beyond adding: the script's fixed edits add a requirement (`add a requirement:`, `amend`), move one to Verification (`move`) or write a Tier 1's spec (`upgrade`), but a person's answ

    Keep `/sdlc:spec`, for running each step by hand, and `sdlc.py lookup`, which `/sdlc:intent` and `/sdlc:spec` call for a host's issue fields: unmeasured, not unused. Raised by the retrospective of 2026-12-20.
    Theme: factory

    ## [2026-12-20-30] [idea] The board's card shows a patch round in progress

    A change in a patch round shows no progress on its board card: the round track knows build rounds (B<n>) and landing rounds (L<n>) only, so while the builder, gate and reviewers work on a patch, the card has no `→ now:` line, and the only s

    The card should say `→ now: patching · <step>` (`P<k>` beside the B and L rows), with the patch round's steps as the build round's are shown (build, gate, review, done or stopped), and a short line of what is being patched: the answers and

    A change at `stage: shipped` that a train put back shows not even the next-step text, which only `stage: test` gets, so its patch round leaves no sign on its card at all (seen on 495's patch round 2). The P rows also show a change collectin
    Theme: factory
    Raised 2026-12-20.

    ## [2026-12-20-29] [idea] Fold factory._unseen_paths() and landing._all_untracked_outside() into one reader. They are copies in two modules, so this needs a pinned-copy decision.

### Call 9

Command:
    mkdir -p "$TMPDIR/b513" && cat > "$TMPDIR/b513/setup.sh" <<'EOF'
    set -e
    S="$1"
    rm -rf "$S"; mkdir -p "$S/.sdlc/work"
    cd "$S"
    printf '.claude/worktrees/\n' > .gitignore
    printf '# Ideas\n\nSeeds.\n\n## [2026-11-21-1] [idea] Reopen a draft\n\nBody one.\nTheme: drafts\n\n## [2026-11-21-2] [idea] Export drafts\n\nBody two.\nTheme: drafts\n\n## [2026-11-21-3] [bug] Drafts crash on open\n\nBody three.\nTheme: drafts\n' > .sdlc/work/inbox.md
    printf '[autopilot]\nenabled = true\ndebt = 12\n' > .sdlc/factory.toml
    git init -q -b main; git add -A; git commit -q -m init
    EOF
    sh "$TMPDIR/b513/setup.sh" "$TMPDIR/b513/repo" && cd "$TMPDIR/b513/repo" && uv run --quiet --script <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py autopilot --preview --usd 5 --hours 1 --seeds 2026-11-21-1 2026-11-21-3
Exit: 0
Output:
          "after": [],
          "command": "/sdlc:intent 2026-11-21-1",
          "group": "decide"
        }
      ],
      "ranking": {
        "path": ".sdlc/reports/autopilot-ranking.md",
        "needed": true,
        "hash": null,
        "lines": [],
        "problems": []
      },
      "question": null,
      "shown": "Goal:\n- theme:drafts \"the drafts theme\", suggested from the register: 2 candidates within the bounds\n- another goal is a new --preview with --goal <it>, and this question asked again\nBounds:\n- seeds: 2026-11-21-1, 2026-11-
      "warnings": [
        "a ranking is needed: 2026-11-21-1 nobody ranked in the register; write the ranking of every candidate to .sdlc/reports/autopilot-ranking.md in the main checkout and run --preview again"
      ],
      "land_auto": true
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds

### Call 10

Command:
    cat > "$TMPDIR/b513/rank.sh" <<'EOF'
    set -e
    mkdir -p "$1/.sdlc/reports"
    printf '*\n' > "$1/.sdlc/reports/.gitignore"
    printf '# Ranking\n\n1. 2026-11-21-1 — high — named — the person led with it\n2. `2026-11-21-3` -- Normal -- judged -- a crash — same files\n' > "$1/.sdlc/reports/autopilot-ranking.md"
    EOF
    sh "$TMPDIR/b513/rank.sh" "$TMPDIR/b513/repo" && cd "$TMPDIR/b513/repo" && uv run --quiet --script <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py autopilot --preview --usd 5 --hours 1 --seeds 2026-11-21-1 2026-11-21-3 | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["ranking"]); print(d["question"]); print(d["shown"][:900]); print([c["id"] for c in d["candidates"]], d["warnings"])'; git status --short
Exit: 0
Output:
    {'path': '.sdlc/reports/autopilot-ranking.md', 'needed': True, 'hash': 'fa0cce13905c9376f282cb46452c8cf5c00b546a6a9c4e87b2e611f3c85b603e', 'lines': [{'seed': '2026-11-21-1', 'place': 1, 'priority': 'high', 'by': 'named', 'why': 'the person
    Run autopilot toward theme:drafts "the drafts theme" (register) until $5.0 or 1.0 hours are spent, review debt reaches 12 or change risk 30, or you turn it off: it plans seeds from the register toward that goal within these bounds, in the o
    Goal:
    - theme:drafts "the drafts theme", suggested from the register: 2 candidates within the bounds
    - another goal is a new --preview with --goal <it>, and this question asked again
    Ranking (proposed by the supervisor, yours to change before the yes; the run's own, never written to the register):
    1. 2026-11-21-1 high, named by you: the person led with it
    2. 2026-11-21-3 normal, judged in scope by the supervisor: a crash — same files
    Bounds:
    - seeds: 2026-11-21-1, 2026-11-21-3; themes: any
    - dollar cap: $5.0; hours: 1.0; level: Tier 2 at most; parallel: 3
    Budgets (the base branch's [autopilot]):
    - review debt limit 12, weights {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}
    - change risk limit 30, weights {"sensitive": 3, "irreversible": 1, "issue": 2, "ci": 1, "behind": 1, "impact": 3, "escalated": 3, "open": 1, "finding": 1, "assumed": 1, "settled": 1, "resolved": 2, "
    ['2026-11-21-1', '2026-11-21-3'] []
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds

### Call 11

Command:
    cd "$TMPDIR/b513/repo" && F=<path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py; uv run --quiet --script $F autopilot --begin --usd 5 --hours 1 --goal theme:drafts --seeds 2026-11-21-1 2026-11-21-3 ; echo "exit $?"; uv run --quiet --script $F autopilot --begin --usd 5 --hours 1 --goal theme:drafts --seeds 2026-11-21-1 2026-11-21-3 --ranking 0000000000000000000000000000000000000000000000000000000000000000; echo "exit $?"; ls .sdlc/reports; ls .git | grep -i autop
Exit: 0
Output:
    {
      "refusals": [
        "2026-11-21-1 nobody ranked in the register, and no --ranking: write the ranking to .sdlc/reports/autopilot-ranking.md, run --preview again and ask again"
      ],
      "warnings": []
    }
    exit 1
    {
      "refusals": [
        "the ranking changed since the preview showed it: run --preview again and ask again"
      ],
      "warnings": []
    }
    exit 1
    autopilot-ranking.md
    sdlc-factory-autopilot-run.lock
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds

### Call 12

Command:
    cd "$TMPDIR/b513/repo" && F=<path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py; uv run --quiet --script $F autopilot --begin --usd 5 --hours 1 --goal theme:drafts --seeds 2026-11-21-1 2026-11-21-3 --ranking fa0cce13905c9376f282cb46452c8cf5c00b546a6a9c4e87b2e611f3c85b603e; echo "exit $?"; ls .sdlc/reports; git status --short; uv run --quiet --script $F autopilot --summary; echo "exit $?"
Exit: 0
Output:
          "why": "the person led with it"
        },
        {
          "seed": "2026-11-21-3",
          "place": 2,
          "priority": "normal",
          "by": "judged",
          "why": "a crash — same files"
        }
      ],
      "register": {
        "start": 3,
        "end": 3,
        "filed": [],
        "drained": [],
        "grew": false
      }
    }
    exit 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds

### Call 13

Command:
    cd <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds; git diff e31cff2cbf7f4c6d47879610c3742db49f527375...HEAD -- plugins/factory/README.md plugins/factory/agents plugins/factory/prompts tests/prompts
Exit: 0
Output:
    --- a/plugins/factory/prompts/autopilot.md
    +++ b/plugins/factory/prompts/autopilot.md
    @@ -7,7 +7,7 @@

     ## wave

    -You are autopilot's planner, while the person is away. Read ${brief}: the run's goal, its level (the highest tier it opens), the room it has, its candidates in rank order, already narrowed to the goal, and what is in flight. Plan toward th
    +You are autopilot's planner, while the person is away. Read ${brief}: the run's goal, its level (the highest tier it opens), the room it has, its candidates in rank order, already narrowed to the goal, and what is in flight. When the brief

     ## intent

    diff --git a/tests/prompts/autopilot-wave.txt b/tests/prompts/autopilot-wave.txt
    index 12c53245..de50be1c 100644
    --- a/tests/prompts/autopilot-wave.txt
    +++ b/tests/prompts/autopilot-wave.txt
    @@ -1 +1 @@
    -You are autopilot's planner, while the person is away. Read .sdlc/reports/autopilot/20261121T000000Z/briefs/wave.md: the run's goal, its level (the highest tier it opens), the room it has, its candidates in rank order, already narrowed to
    \ No newline at end of file
    +You are autopilot's planner, while the person is away. Read .sdlc/reports/autopilot/20261121T000000Z/briefs/wave.md: the run's goal, its level (the highest tier it opens), the room it has, its candidates in rank order, already narrowed to
    \ No newline at end of file

### Call 14

Command:
    cd "$TMPDIR/b513" && sh setup.sh "$TMPDIR/b513/repo2" && sh rank.sh "$TMPDIR/b513/repo2" && cd repo2 && printf '1. 2026-11-21-1 — urgent — named — x\n' > .sdlc/reports/autopilot-ranking.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py autopilot --preview --usd 5 --hours 1 --seeds 2026-11-21-1 2026-11-21-3 | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["question"]); print(d["warnings"])'
Exit: 0
Output:
    None
    ['the ranking in .sdlc/reports/autopilot-ranking.md: 2026-11-21-1\'s priority "urgent" is none of high, normal or low: write one of them', 'the ranking in .sdlc/reports/autopilot-ranking.md: the ranking leaves out 2026-11-21-3: give it a li
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds

### Call 15

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -p no:cacheprovider -k "planner_keeps or approved_order or ranked_run or summary_lists or drafts_the_ranking or grants_no_other or quotes_the_preview"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 168 deselected in 1.35s

### Call 16

Command:
    cat > "$TMPDIR/b513/e2e.sh" <<'EOF'
    B="$TMPDIR/b513"
    F=<path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py
    A="--usd 5 --hours 1 --goal theme:drafts --seeds 2026-11-21-1 2026-11-21-3"
    sh "$B/setup.sh" "$B/e2e" && cd "$B/e2e" || exit 1
    show() { python3 -I -c 'import json,sys; d=json.load(sys.stdin); print("needed", d["ranking"]["needed"], "hash", d["ranking"]["hash"]); print("question", d["question"]); print("warnings", d["warnings"]); print(d["shown"].split("Bounds:")[0])'; }
    echo "== preview, no ranking"; uv run --quiet --script $F autopilot --preview $A | show
    sh "$B/rank.sh" "$B/e2e"
    echo "== preview, ranking"; uv run --quiet --script $F autopilot --preview $A | show
    H=$(shasum -a 256 .sdlc/reports/autopilot-ranking.md | cut -d' ' -f1)
    echo "== begin, no --ranking"; uv run --quiet --script $F autopilot --begin $A; echo "exit $?"
    echo "== begin, wrong hash"; uv run --quiet --script $F autopilot --begin $A --ranking 0000000000000000000000000000000000000000000000000000000000000000; echo "exit $?"
    echo "== begin, shown hash $H"; uv run --quiet --script $F autopilot --begin $A --ranking $H; echo "exit $?"
    echo "== after"; ls .sdlc/reports; git status --short; echo "register diff:"; git diff --stat -- .sdlc/work/inbox.md
    EOF
    sh "$TMPDIR/b513/e2e.sh"
Exit: 0
Output:
      "ranking": [
        {
          "seed": "2026-11-21-1",
          "place": 1,
          "priority": "high",
          "by": "named",
          "why": "the person led with it"
        },
        {
          "seed": "2026-11-21-3",
          "place": 2,
          "priority": "normal",
          "by": "judged",
          "why": "a crash — same files"
        }
      ]
    }
    exit 0
    == after
    register diff:

