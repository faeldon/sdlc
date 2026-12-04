# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1b5ae5d5-aea5-4651-8842-a3f8eec1c1af
Task: land-review

### Call 1

Command:
    ls .sdlc/work/277-landing-rerun-keeps-changed-since .sdlc/work/277-landing-rerun-keeps-changed-since/build; cat .sdlc/work/277-landing-rerun-keeps-changed-since/intent.md; git diff df83cb55e2977bb499ca97928c3b4939a25a5c1a...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/behaviour.md                   |  19 ++
     .../reviews/round-1/code.md                        |  10 +
     .../reviews/round-1/docs.md                        |   8 +
     .../reviews/round-1/security.md                    |  18 ++
     .../reviews/round-1/test.md                        |  13 ++
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   9 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   4 +
     .../runs/mended                                    |   2 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/step.md                                   |   6 +
     plugins/factory/scripts/landing.py                 |  10 +-
     tests/test_land.py                                 |  28 +++
     28 files changed, 910 insertions(+), 3 deletions(-)

### Call 2

Command:
    git diff df83cb55e2977bb499ca97928c3b4939a25a5c1a...HEAD -- plugins tests; cat .sdlc/work/277-landing-rerun-keeps-changed-since/build/land-2.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: fd3e5ab06283bc81
    Exit: 0
    Seconds: 257.5
    Waited: 297.3
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 3

Command:
    grep -n "def _commit_failed" -A12 plugins/factory/scripts/landing.py | head -30; uv run --group dev pytest tests/test_land.py::test_a_landing_rerun_after_a_failed_commit_keeps_what_no_review_read -q 2>&1 | tail -5
Exit: 0
Output:
    1621:def _commit_failed(root: Path, folder: Path) -> bool:
    1622-    """Whether a landing stopped after `sdlc.py ship` and before its commit: `HEAD`'s message has
    1623-    no `Sdlc-Landed:` line and `HEAD`'s `intent.md` isn't shipped. One a person shipped and
    1624-    committed by hand says `stage: shipped` in `HEAD`, and is never committed again."""
    1625-    if f"\n{factory.LANDED}: " in "\n" + (factory._git(root, "log", "-1", "--format=%B") or ""):
    1626-        return False
    1627-    rel = (folder / "intent.md").relative_to(root).as_posix()
    1628-    return (
    1629-        factory.frontmatter(factory._git(root, "show", f"HEAD:{rel}") or "").get("stage")
    1630-        != "shipped"
    1631-    )
    1632-
    1633-
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 6.17s

