# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 32dea9bd-3fee-4dcf-b28e-741fcdef77b2
Task: review

### Call 1

Command:
    cd .sdlc/work/398-delete-round-selector && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -80 && cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 443.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/398-delete-round-selector && ls -la round-check.sh .sdlc/round-* tests/test_round_tests.py; git ls-files -s round-check.sh; cat round-check.sh; grep -n 'round\|sensitive' -A6 .sdlc/config.toml | head -40; grep -n 'round-tests\|round-corpus' tests/test_windows.py; grep -n "build round" .sdlc/SDLC.md; grep -n 'check.sh' tests/test_factory_depth.py
Exit: 0
Output:
    30:sensitive = [
    31-  ".claude-plugin/",
    32-  ".claude/settings.json",
    33-  "scripts/trackers/",
    34-  "check.sh",
    35-  ".github/workflows/",
    36-  "scripts/closing.py",
    69:service. A factory build round's gate is `./check.sh` too, in full, as are the landing's tip gate,
    126:    """398: this repo's own `[review] sensitive` names `check.sh`, the gate every build round and
    132:    assert (ROOT / "check.sh").exists()
    133:    assert sdlc.risk_paths(["check.sh"], sensitive) == ["check.sh"], sensitive
    285:    _report(root, 1, "Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n")
    357:    [["src/secret/"], ["*.toml"], ["check.sh", ".claude/*"], ["src/*/key.py"], []],
    360:    paths = ["src/secret/key.py", "check.sh", ".claude/settings.json", "pyproject.toml", "a.py"]
    424:    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    428:        "./check.sh runs on each build before any reviewer (up to 2 fixes a round), code, "
    434:    assert "gate ./check.sh runs" in _question(root, capsys), "the change's own copy never counts"
    537:    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    540:    assert lines[0] == "Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)"
    809:    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'

### Call 3

Command:
    ls .sdlc/ tests/ | grep -i round; grep -c 'round' .sdlc/config.toml; grep -n 'round' .sdlc/config.toml .sdlc/SDLC.md; sed -n 1,30p .sdlc/config.toml; ./round-check.sh --help >/dev/null 2>&1; echo; git status --short | head -20
Exit: 0
Output:
    policy = "AGENTS.md"
    # A diff that changes what sdlc.py reads or does can make any of these false: the README (what a
    # user does), docs/REFERENCE.md (every key and default) and docs/CONTRIBUTING.md (how it's built).
    context = ["AGENTS.md", "README.md", "docs/REFERENCE.md", "docs/CONTRIBUTING.md"]

    [archive]
    # Numbered by GitHub issues on faeldon/sdlc, and archived to them.
    target = "github"

    [git]
    # Nothing public names the agent (AGENTS.md): .claude/settings.json hides the harness's lines.
    attribution = false

    [review]
    # Changes here get the deep review. The manifests decide what installs. The shared settings hold
    # the permissions and attribution. The trackers touch a host's GitHub. check.sh and the workflows
    # are the gates themselves, local and CI. Close, the push, the main lock and the factory's landing
    # are where a mistake costs a host's work or history.
    sensitive = [
    Command did not complete within its 420s timeout and was moved to the background (ID: b245bm4al). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-398-delete-round-selector/32dea9

### Call 4

Command:
    pkill -f 'round-check.sh' ; pkill -f '398-delete-round-selector/check.sh'; sleep 1; ps aux | grep -c '[r]ound-check'; git status --short | head
Exit: none (Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Destructive or Unwanted Actions]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: If another way does no)
Output:
    Permission for this action was denied by the Claude Code auto mode classifier. Reason: [Destructive or Unwanted Actions]. If you have other tasks that don't depend on this action, continue working on those. IMPORTANT: If another way does no

### Call 5

Command:
    git status --short | head; git ls-files | grep -c 'round-tests\|round-corpus\|test_round_tests'
Exit: 75
Output:
    398-delete-round-selector: the machine's slots stayed short for 300.7s, so the command didn't run

## Run 2

Session: ea31618e-426c-4e41-9c21-c7ca8f5c8f22
Task: mend
Replaced: 09b8eeaaca15170f

### Call 1

Command:
    ls .sdlc/work/398-delete-round-selector .sdlc/work/398-delete-round-selector/build; git log --oneline -3; git status --short
Exit: 0
Output:
    .sdlc/work/398-delete-round-selector/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    16990311 File 2026-12-16-7
    a719552c Close 396-spawn-git-in-tests
    ad90d766 Start git by posix_spawn in the test harness on macOS
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     D .sdlc/round-corpus.json
     D .sdlc/round-corpus.py
     D .sdlc/round-tests.py
     M round-check.sh
     M tests/test_factory_depth.py
     D tests/test_round_tests.py
     M tests/test_windows.py
    ?? .sdlc/work/398-delete-round-selector/

### Call 2

Command:
    cat round-check.sh; git diff -- .sdlc/config.toml .sdlc/SDLC.md tests/test_factory_depth.py tests/test_windows.py; git ls-files -s round-check.sh; ls -l round-check.sh
Exit: 0
Output:
    +
    +
     def _light_round(tmp_path: Path, tier: object, factory_toml: str | None = None) -> Path:
         """A change at `tier` whose first build touches no sensitive path, with no review yet."""
         root = _change(tmp_path, tier, "build", config=LISTED)
    diff --git a/tests/test_windows.py b/tests/test_windows.py
    index 4444600f..55f08dd9 100644
    --- a/tests/test_windows.py
    +++ b/tests/test_windows.py
    @@ -44,8 +44,6 @@ SCRIPTS = [
         # This repo's own retro indicators and evidence, which the retrospective runs on Windows as
         # anywhere.
         REPO / ".sdlc" / "function-heat.py",
    -    REPO / ".sdlc" / "round-tests.py",
    -    REPO / ".sdlc" / "round-corpus.py",
         REPO / ".sdlc" / "comment-health.py",
         REPO / ".sdlc" / "evidence.py",
     ]
    100755 e2ca57723843b931d9861d73fcd7c4a10ce70903 0	round-check.sh
    -rwxr-xr-x@ 1 jafaeldon  staff  365 Dec 16 11:06 round-check.sh

### Call 3

Command:
    grep -n 'round-check\|round-tests\|round_check\|round-corpus' .sdlc/SDLC.md .sdlc/config.toml tests/test_windows.py tests/test_factory_depth.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    uv run --group dev pytest tests/test_factory_depth.py::test_the_gate_itself_is_reviewed_in_depth tests/test_windows.py tests/test_defaults.py -q -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 55%]
    ........................................................................ [ 74%]
    ........................................................................ [ 92%]
    .............................                                            [100%]
    389 passed in 41.52s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: none (The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that )
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/398-delete-round-selector/guide/review.md"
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

### Call 7

Command:
    test ! -e .sdlc/round-tests.py && test ! -e .sdlc/round-corpus.py && test ! -e .sdlc/round-corpus.json && test ! -e tests/test_round_tests.py
Exit: 0
Output:
    (Bash completed with no output)

