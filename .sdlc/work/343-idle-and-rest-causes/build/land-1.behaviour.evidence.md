# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 83b448f2-8f4e-48ba-90c8-176ff28f8b2f
Task: land-review

### Call 1

Command:
    D=.sdlc/work/343-idle-and-rest-causes; ls -R $D; cat $D/intent.md $D/spec.md $D/checks.md; git diff --stat 770e58ac675e4aab75549c56d154cd43c377c84f...HEAD
Exit: 0
Output:
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../343-idle-and-rest-causes/runs/spec-draft.md    |  183 ++
     .../runs/spec-questions.md                         |   18 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/343-idle-and-rest-causes/runs/step.md   |    6 +
     .sdlc/work/343-idle-and-rest-causes/spec.md        |  183 ++
     docs/REFERENCE.md                                  |   31 +-
     scripts/closing.py                                 |   63 +-
     scripts/factory_records.py                         |   45 +
     scripts/metrics.py                                 |  175 +-
     scripts/retro.py                                   |   76 +-
     tests/test_archive.py                              |  139 +-
     tests/test_metrics.py                              |  123 +-
     tests/test_modules.py                              |   99 +
     tests/test_retro.py                                |   96 +-
     52 files changed, 4928 insertions(+), 110 deletions(-)

### Call 2

Command:
    D=.sdlc/work/343-idle-and-rest-causes; head -30 $D/build/land-1.gate.md; tail -15 $D/build/land-1.gate.md; cat $D/reviews/round-2/behaviour.md $D/reviews/round-1/behaviour.md $D/decision.md $D/notes.md $D/entries.md
Exit: 0
Output:
    # Notes

    - [x] `tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the → dropped: duplicate of the adoption-test bug filed from the `tests/test_adoption.py:454` item
      person's global git config: with `commit.gpgsign=true` there, close's commit runs `gpg`, which
      the test's narrowed `PATH` (git, uv, python3 alone) can't find, and the test fails (round 1's
      gate). Isolate it from the global config (`GIT_CONFIG_GLOBAL` pointed at an empty file, or
      `commit.gpgsign=false` in the scratch repo). Not this change's code, so left out of it.

    - [x] pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and f
    - [x] pre-existing: tests/test_adoption.py:423: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so with `commit.gpgsign=true` close's commit can't find `gpg` on the test's narrowed PATH and t
    - [x] pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config, so close's commit fails with `cannot run gpg` when `commit.gpgsign` is true (the gate record's
    # 343-idle-and-rest-causes — entries

    ## [2026-12-12-13] [bug] The no-tracker adoption test reads the person's global git config and fails when commit signing is on

    Found by the review of 343-idle-and-rest-causes.
    pre-existing: tests/test_adoption.py:454: `test_with_no_tracker_a_change_runs_where_gh_doesnt_exist` reads the person's global git config. With `commit.gpgsign=true`, close's commit can't find `gpg` on the test's narrowed `PATH` and fails,

    Severity: med
    Paths: tests/test_adoption.py

### Call 3

Command:
    git diff 770e58ac675e4aab75549c56d154cd43c377c84f...HEAD -- scripts docs
Exit: 0
Output:
    -        n = next(iter(causes.values()))["changes"]
    -        by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())
    -        text += f" Ready and waiting by cause (of {n}): {by}."
    +    for title, key, names in (
    +        ("Ready and waiting by cause", "ready_causes", READY_NAMES),
    +        ("Idle by cause", "idle_causes", IDLE_NAMES),
    +    ):
    +        causes = lead.get(key) or {}
    +        if causes:
    +            # The count most causes share heads the sentence; a cause counted over fewer says so.
    +            n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
    +            by = ", ".join(
    +                f"{names[k]} {round(v['share'] * 100)}%"
    +                + (f" (of {v['changes']})" if v["changes"] != n else "")
    +                for k, v in causes.items()
    +            )
    +            text += f" {title} (of {n}): {by}."
         n = lead["unmeasured"]
         if n:
             text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."

### Call 4

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_modules.py -n 4 -k "idle or decide_waits or round_gates or answer_tasks or ready_split or ready_wait or ready_causes or lead_trailer or lead_shares or cause_field or no_split_without_events or before_the_times"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....................                                                    [100%]
    21 passed in 5.99s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/343-idle-and-rest-causes/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 6

Command:
    git log --oneline -3 770e58ac675e4aab75549c56d154cd43c377c84f; git status --short | head; grep -n "^from collections\|Counter" scripts/retro.py | head -3; grep -n "def retro\|def closed_changes\|def parse_trailers\|def lead_view\|def _closed" scripts/retro.py scripts/sdlc.py scripts/metrics.py scripts/closing.py
Exit: 0
Output:
    770e58ac The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
     M .sdlc/work/343-idle-and-rest-causes/runs/land-step.md
     M .sdlc/work/343-idle-and-rest-causes/runs/land-times.jsonl
     M .sdlc/work/343-idle-and-rest-causes/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/343-idle-and-rest-causes/build/land-1.gate.md
    33:from collections import Counter
    497:    counts = Counter(rec["work"]["class"] for rec in changes if rec["work"]["class"])
    523:    why: Counter = Counter()
    scripts/retro.py:1635:def lead_view(changes: list[dict]) -> dict:
    scripts/retro.py:3083:def retro_report(
    scripts/retro.py:4063:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    scripts/retro.py:5399:def retro_insights(home: Path, cfg: dict, today: date | None = None) -> dict:
    scripts/sdlc.py:7542:def closed_changes(
    scripts/sdlc.py:8554:def retrospectives(home: Path, trunk: str | None) -> list[dict]:
    scripts/sdlc.py:9246:def retro_due(home: Path, cfg: dict) -> dict:
    scripts/metrics.py:2066:def parse_trailers(body: str | None) -> dict | None:

### Call 7

Command:
    sed -n 7542,7590p scripts/sdlc.py; sed -n 300,372p scripts/closing.py; sed -n 440,490p scripts/closing.py; grep -n "def _branch_files\|def work_rel\|def _ledger_dir\|bind\|_closing = \|def _load" scripts/sdlc.py | head -30; grep -n "_lead_text\|lead_view(" scripts/retro.py
Exit: 0
Output:
        timezone, since `created:` is the local day `new` stamped (`date.today()`), never after `now`
        (east of UTC, UTC midnight of that day can still lie ahead), and `now` when there is no day.
        A day the platform can't place falls back to UTC midnight."""
    1050:def work_rel(root: Path) -> str:
    3971:def _ledger_dir(root: Path) -> Path | None:
    8331:def _load_metrics():
    8345:def _load_factory_records():
    8348:    their binding, as `sdlc.factory_records`, so a test's stand-in here reaches them too."""
    8380:def _load_retro():
    8393:def _load_closing():
    8408:def _load_updates():
    8423:def _load_ci_reading():
    8438:def _load_upstream():
    8452:def _load_board():
    1635:def lead_view(changes: list[dict]) -> dict:
    1695:def _lead_text(lead: dict) -> str:
    1854:        "lead": lead_view(changes),
    1924:    `n`: the closed `changes`; `lead`, `lead_view()`'s `ways`; `throughput`, each way's closed
    2758:            values["cycle"] += "\n\n" + _lead_text(process["lead"])
    2782:        values["cycle"] = _lead_text(process["lead"])

### Call 8

Command:
    S=$(mktemp -d) && mkdir "$S/base" && git archive 770e58ac675e4aab75549c56d154cd43c377c84f scripts templates defaults .claude-plugin | tar -x -C "$S/base" && cat > "$S/e2e.py" <<'EOF'
    import importlib.util, sys
    from datetime import UTC, datetime
    from pathlib import Path

    def load(root, name):
        spec = importlib.util.spec_from_file_location(name, Path(root) / "scripts" / "sdlc.py")
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

    new = load(sys.argv[1], "new_sdlc"); old = load(sys.argv[2], "old_sdlc")
    home = Path(sys.argv[1])
    changes = new.closed_changes(home, None, "main")
    ev = [{"kind": "runtime", "ts": datetime.now(UTC)}]
    n = bad = failed = 0
    tot = dict.fromkeys(new.metrics.IDLE_CAUSES, 0); tidle = 0; lines = []
    for c in changes:
        m = c.get("metrics") or {}
        was = m.get("lead")
        if not was or was.get("source") != "runs":
            continue
        name = c.get("name") or c.get("dir")
        name = name or new._git(home, "show", "-s", "--format=%s", c["close_sha"]).split(" ", 1)[1].strip()
        branch = c["close_sha"] + "^"
        folder = None
        for w in (new.work_rel(home), "work"):
            if new._git(home, "show", f"{branch}:{w}/{name}/intent.md"):
                folder = f"{w}/{name}"; break
        if folder is None:
            continue
        text = new._git(home, "show", f"{branch}:{folder}/intent.md")
        errors = []
        line, word = new.closing._lead_line(home, branch, folder, text, True, ev, errors)
        if not line or word:
            failed += 1; print("FAILED", name, word, errors); continue
        lead = new.metrics.parse_trailers(line)["lead"]
        if "idle" not in lead:
            continue
        n += 1
        parts = [lead[f"idle_{x}"] for x in new.metrics.IDLE_CAUSES]
        waits = [lead.get(f"wait_{x}") for x in new.metrics.READY_CAUSES]
        if sum(parts) != lead["idle"] or min(parts) < 0 or ("ready_wait" in lead and (sum(waits) != lead["ready_wait"] or min(waits) < 0)) or abs(lead["idle"] - was.get("idle", -99)) > 1:
            bad += 1; print("BAD", name, lead, was.get("idle"))
        for x in new.metrics.IDLE_CAUSES: tot[x] += lead[f"idle_{x}"]
        tidle += lead["idle"]; lines.append(lead)
    print("closes", len(changes), "replayed", n, "bad", bad, "failed", failed)
    print("idle shares (no answer events)", {k: round(v / tidle, 2) for k, v in tot.items()})
    a, b = old.retro.lead_view(changes), new.retro.lead_view(changes)
    for k in a:
        if a[k] != b[k]: print("DIFFERS", k)
    print("new keys", sorted(set(b) - set(a)), "idle_causes on history", b["idle_causes"])
    print("ready old", a["ready_causes"]); print("ready new", b["ready_causes"])
    print("text same", old.retro._lead_text(a) == new.retro._lead_text(b))
    mixed = [dict(c, metrics=dict(c.get("metrics") or {})) for c in changes]
    slots = [c for c in mixed if (c["metrics"].get("lead") or {}).get("source") == "runs"][-len(lines[-5:]):]
    for c, l in zip(slots, lines[-5:]): c["metrics"]["lead"] = l
    print(new.retro._lead_text(new.retro.lead_view(mixed)))
    EOF
    uv run --group dev python "$S/e2e.py" "$PWD" "$S/base"
Exit: 0
Output:
    closes 334 replayed 168 bad 0 failed 0
    idle shares (no answer events) {'decide': 0.24, 'asked': 0.0, 'gate': 0.09, 'slot': 0.13, 'rest': 0.54}
    new keys ['idle_causes'] idle_causes on history {}
    ready old {'checks': {'share': 0.0, 'changes': 29}, 'asked': {'share': 0.06, 'changes': 29}, 'train': {'share': 0.0, 'changes': 29}, 'slot': {'share': 0.0, 'changes': 29}, 'rest': {'share': 0.94, 'changes': 29}}
    ready new {'checks': {'share': 0.0, 'changes': 29}, 'asked': {'share': 0.06, 'changes': 29}, 'train': {'share': 0.0, 'changes': 29}, 'slot': {'share': 0.0, 'changes': 29}, 'rest': {'share': 0.94, 'changes': 29}}
    text same True
    | Tier | Way | Changes | Median lead | 85th percentile |
    |---|---|---|---|---|
    | 1 | factory | 81 | 2h 27m | 7h 54m |
    | 1 | manual | 1 | 4h 9m | 4h 9m |
    | 2 | factory | 87 | 3h 5m | 10h 18m |
    | 2 | manual | 1 | 7h 5m | 7h 5m |

    Lead time's shares: queued 14% (of 170), agents working 9% (of 170), idle 27% (of 170), ready and waiting 30% (of 170), landing 21% (of 168). Ready and waiting by cause (of 29): its checks 0%, the person asked 3%, a train 0%, the gate runni

### Call 9

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/work/343-idle-and-rest-causes/runs/land-step.md
     M .sdlc/work/343-idle-and-rest-causes/runs/land-times.jsonl
     M .sdlc/work/343-idle-and-rest-causes/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/343-idle-and-rest-causes/build/land-1.gate.md

### Call 10

Command:
    ls -td "${TMPDIR:-/tmp}"/tmp.*/e2e.py | head -1
Exit: 0
Output:
    <tmp>//tmp.INoRCadyFt/e2e.py

### Call 11

Command:
    uv run --group dev python <tmp>//tmp.INoRCadyFt/e2e.py "$PWD" <tmp>//tmp.INoRCadyFt/base
Exit: 0
Output:
    closes 334 replayed 168 bad 0 failed 0
    idle shares (no answer events) {'decide': 0.24, 'asked': 0.0, 'gate': 0.09, 'slot': 0.13, 'rest': 0.54}
    new keys ['idle_causes'] idle_causes on history {}
    ready old {'checks': {'share': 0.0, 'changes': 29}, 'asked': {'share': 0.06, 'changes': 29}, 'train': {'share': 0.0, 'changes': 29}, 'slot': {'share': 0.0, 'changes': 29}, 'rest': {'share': 0.94, 'changes': 29}}
    ready new {'checks': {'share': 0.0, 'changes': 29}, 'asked': {'share': 0.06, 'changes': 29}, 'train': {'share': 0.0, 'changes': 29}, 'slot': {'share': 0.0, 'changes': 29}, 'rest': {'share': 0.94, 'changes': 29}}
    text same True
    | Tier | Way | Changes | Median lead | 85th percentile |
    |---|---|---|---|---|
    | 1 | factory | 81 | 2h 27m | 7h 54m |
    | 1 | manual | 1 | 4h 9m | 4h 9m |
    | 2 | factory | 87 | 3h 5m | 10h 18m |
    | 2 | manual | 1 | 7h 5m | 7h 5m |

    Lead time's shares: queued 14% (of 170), agents working 9% (of 170), idle 27% (of 170), ready and waiting 30% (of 170), landing 21% (of 168). Ready and waiting by cause (of 29): its checks 0%, the person asked 3%, a train 0%, the gate runni

