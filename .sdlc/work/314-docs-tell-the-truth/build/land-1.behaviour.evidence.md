# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 23b30bfb-0ea7-4414-9534-2600e8608530
Task: land-review

### Call 1

Command:
    ls .sdlc/work/314-docs-tell-the-truth .sdlc/work/314-docs-tell-the-truth/build .sdlc/work/314-docs-tell-the-truth/reviews/* && git log --oneline dd9537a691ff8c62933af9026659b15d4c13312d..HEAD && git diff --stat dd9537a691ff8c62933af9026659b15d4c13312d...HEAD && git status --short
Exit: 0
Output:
     .../314-docs-tell-the-truth/runs/land-times.jsonl  |   2 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .sdlc/work/314-docs-tell-the-truth/runs/step.md    |   6 +
     AGENTS.md                                          |   9 +-
     docs/REFERENCE.md                                  |  14 +-
     plugins/factory/README.md                          |  13 +-
     plugins/factory/agents/builder.md                  |   5 +-
     plugins/factory/scripts/landing.py                 |   9 +-
     skills/ship/factory.md                             |   8 +-
     templates/checks.md                                |   5 +-
     38 files changed, 1763 insertions(+), 32 deletions(-)
     M .sdlc/work/314-docs-tell-the-truth/build/land-accept.md
     M .sdlc/work/314-docs-tell-the-truth/runs/land-step.md
     M .sdlc/work/314-docs-tell-the-truth/runs/land-times.jsonl
     M .sdlc/work/314-docs-tell-the-truth/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/314-docs-tell-the-truth/build/land-1.gate.md

### Call 2

Command:
    git diff dd9537a691ff8c62933af9026659b15d4c13312d...HEAD -- . ':!.sdlc/work'; ls .sdlc/work/314-docs-tell-the-truth/decisions.md; cat .sdlc/work/314-docs-tell-the-truth/notes.md .sdlc/work/314-docs-tell-the-truth/decision.md
Exit: 0
Output:
    - None: the change has no `decisions.md`.

    **For the person at ship**
    - Look first at `templates/checks.md`. It is an irreversible path, and the intent's *Affected* contracts and Approach already name this edit. The builder's quote in `plugins/factory/agents/builder.md` changes with it.
    - `plugins/factory/scripts/landing.py` is a sensitive path; the builder reports that only its docstring changed.
    - `_run_check()`'s own docstring in `factory.py` (line 5528) still says it is the one place the script runs a host's command. So one false copy of the claim remains after this lands; it is proposed as a low bug below.
    - The reviewers did not run `checks.md`. The builder's evidence cites an `sdlc.py accept 314` run, and the checks were not run against the base to see them fail.

    - IMPACT: patch — docs, docstrings and one template note now match the code; no behaviour changes and nobody has to do anything differently.

    **Undone items**
    - UNDONE: pre-existing: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also run host comman
    - UNDONE: pre-existing: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls itself "the one place this script runs a host's command", the same claim this change corrects in `landing.py`'s docstring, the README an
    - UNDONE: pre-existing: plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command", but `_run_setup()` and `shots()` run host commands from the same script → dropped:
    - UNDONE: pre-existing: guide/process.md:292: says `/sdlc:ship` reruns a change's `checks.md` check before it commits, and leaves out the factory landing's `factory.py accept` → seed: Say in the process guide who reruns a factory change's c
    - UNDONE: pre-existing: [context] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script run host commands too. T
    - UNDONE: pre-existing: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case the change ad

    **How to recover**
    - RECOVER: templates/checks.md: `git revert` the change's commit, which restores the note and its hash in `.sdlc/setup.json`. A host that already copied the new note keeps it; it is the host's text and changes no behaviour.

### Call 3

Command:
    grep -nE "def (_run_check|_run_setup|shots|child_env|_run_loop|unrecorded|evidence_problems)\b|child_env\(|_sh\(|\"sh\", \"-c\"" plugins/factory/scripts/*.py; grep -n "FILES" -A12 .sdlc/function-heat.py | head -30
Exit: 0
Output:
    34-    "scripts/sdlc.py",
    35-    "scripts/closing.py",
    36-    "plugins/factory/scripts/factory.py",
    37-    "plugins/factory/scripts/landing.py",
    38-    "plugins/factory/scripts/evidence.py",
    39-    "plugins/factory/scripts/parking.py",
    40-    "plugins/factory/scripts/run_state.py",
    41-    "plugins/factory/scripts/autopilot.py",
    42-]
    43-# Each file's top, cut so every file's rows at their widest stay under the retrospective's
    44-# `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    45-TOP = 12
    --
    175:    files = argv or FILES
    176-    print(rows(heat(root, base, files)))
    177-    return 0
    178-
    179-
    180-if __name__ == "__main__":
    181-    sys.exit(main(sys.argv[1:]))

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/guide/review.md"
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

### Call 5

Command:
    uv run --group dev pytest tests/test_defaults.py tests/test_skills.py tests/test_modules.py -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 48%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 77%]
    ........................................................................ [ 86%]
    ........................................................................ [ 96%]
    ...........................                                              [100%]
    747 passed in 75.40s (0:01:15)

### Call 6

Command:
    grep -n -A14 "^def child_env" plugins/factory/scripts/factory.py; grep -n -A10 "^def evidence_problems" plugins/factory/scripts/evidence.py; grep -n -A16 "^def unrecorded" plugins/factory/scripts/evidence.py; grep -n "subprocess\.\(run\|Popen\)" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3637:        got = subprocess.run(["git", "-C", str(root), "cat-file", "blob", sha], capture_output=True)
    plugins/factory/scripts/landing.py:3893:    done = subprocess.run(["git", "-C", str(root), "rebase", "--continue"], capture_output=True,
    plugins/factory/scripts/factory.py:511:        out = subprocess.run(
    plugins/factory/scripts/factory.py:524:        out = subprocess.run(
    plugins/factory/scripts/factory.py:4727:    out = subprocess.run(
    plugins/factory/scripts/factory.py:5478:            done = subprocess.run(
    plugins/factory/scripts/factory.py:5531:    Its environment is `child_env(jobs)`. Raises what `subprocess.run` raises."""
    plugins/factory/scripts/factory.py:5533:        return subprocess.run(
    plugins/factory/scripts/factory.py:5537:    return subprocess.run(
    plugins/factory/scripts/factory.py:6897:        done = subprocess.run(
    plugins/factory/scripts/factory.py:8168:        done = subprocess.run(
    plugins/factory/scripts/factory.py:8643:        done = subprocess.run(
    plugins/factory/scripts/factory.py:8683:        done = subprocess.run(
    plugins/factory/scripts/factory.py:9689:        done = subprocess.run(
    plugins/factory/scripts/factory.py:9895:def _stop(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/factory.py:9899:        subprocess.run(
    plugins/factory/scripts/factory.py:9995:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    plugins/factory/scripts/factory.py:10020:) -> tuple[subprocess.Popen | None, int | None]:
    plugins/factory/scripts/factory.py:10051:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:10104:                    done = subprocess.run(

### Call 7

Command:
    git status --short; grep -rn "evidence_problems(" plugins/factory/scripts/ | head -20; grep -n "def cmd_verdicts\|def verdicts" plugins/factory/scripts/*.py
Exit: 0
Output:
     M .sdlc/work/314-docs-tell-the-truth/build/land-accept.md
     M .sdlc/work/314-docs-tell-the-truth/runs/land-step.md
     M .sdlc/work/314-docs-tell-the-truth/runs/land-times.jsonl
     M .sdlc/work/314-docs-tell-the-truth/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/314-docs-tell-the-truth/build/land-1.gate.md
    plugins/factory/scripts/run_state.py:234:        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    plugins/factory/scripts/run_state.py:239:                found = factory.evidence.evidence_problems(root, folder, reply, role)
    plugins/factory/scripts/evidence.py:21:The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    plugins/factory/scripts/evidence.py:88:# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    plugins/factory/scripts/evidence.py:644:# The words each evidence problem is said in (`evidence_problems()`), which `mend_causes()` reads
    plugins/factory/scripts/evidence.py:676:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/landing.py:2246:    `evidence_problems()`; empty when the builder says, with its evidence, that the fix was already
    plugins/factory/scripts/landing.py:2258:    if problems := factory.evidence.evidence_problems(root, folder, path, "builder"):
    plugins/factory/scripts/landing.py:3982:            found = factory.evidence.evidence_problems(root, folder, file, role)
    plugins/factory/scripts/factory.py:3989:def cmd_verdicts(

### Call 8

Command:
    for l in 5478 8168 8643 8683; do echo "== $l"; sed -n "$l,$((l+3))p" plugins/factory/scripts/factory.py; done; for l in 1786 1804 1851 2052 2428 2509 3249; do echo "== L$l"; sed -n "$l,$((l+2))p" plugins/factory/scripts/landing.py; done
Exit: 0
Output:
    == L1851
            done = subprocess.run(
                ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
            )
    == L2052
                done = subprocess.run(
                    ["git", "-C", str(root), "rebase", "-q", "--onto", onto, mine["on"]],
                    capture_output=True, encoding="utf-8", env={**os.environ, "GIT_EDITOR": "true"},
    == L2428
        done = subprocess.run(
            ["git", "-C", str(root), "diff", "--quiet", a, b, "--", ".",
             f":(exclude){factory.work_rel(root)}"],
    == L2509
        done = subprocess.run(
            ["git", "-C", str(tree), "reset", "-q", "--keep", mine["pre"]],
            capture_output=True, encoding="utf-8",
    == L3249
        done = subprocess.run(
            [sys.executable, str(factory.FACTORY_SCRIPT), *argv], cwd=cwd, env=_run_env(main),
            capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py config
Exit: 0
Output:
        },
        "checks.md": {
          "path": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/templates/checks.md",
          "source": "plugin"
        },
        "findings.md": {
          "path": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/templates/findings.md",
          "source": "plugin"
        },
        "retro.md": {
          "path": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/templates/retro.md",
          "source": "plugin"
        },
        "changelog.md": {
          "path": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/templates/changelog.md",
          "source": "plugin"
        }
      },
      "warnings": []
    }

### Call 10

Command:
    grep -nw "only" plugins/factory/scripts/landing.py | grep -E "only.{0,2}$"; grep -n "Every host command\|four scripts\|with its output and" docs/REFERENCE.md .sdlc/config.toml skills/ship/factory.md plugins/factory/README.md
Exit: 0
Output:
    32:command. Of those, two run a host's command: `accept` (a change's own checks, as stacked, only
    1596:    (`proposed`)). The gate's rule is the script's, never only the skill's: a change only a
    2685:    """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
    3537:    """`git rebase --onto <onto> <upstream>`, the one rebase `resolve` runs: when only
    plugins/factory/README.md:990:Every host command and agent session the factory starts (the check and the build, the worktree

