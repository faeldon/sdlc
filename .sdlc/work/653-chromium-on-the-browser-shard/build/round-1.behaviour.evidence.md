# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5c2e3da3-8753-4d3c-b460-a02eb370294d
Task: review

### Call 1

Command:
    cd .sdlc/work/653-chromium-on-the-browser-shard && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -40; cat decisions.md 2>/dev/null | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) | tail -15
Exit: 0
Output:
    - [ ] D1 (builder round 1, default): Leave `check.yml`'s Linux job without `SDLC_BROWSER: required` in this change? The Approach doesn't include it. Going ahead without it unless told otherwise.
      - OPTION: leave it out — the change stays within its Approach and `check.yml`'s review; a failed install there already fails its own step, so only a launch that breaks some other way skips quietly
      - OPTION: add it — one line, closes the same quiet skip in CI and makes CONTRIBUTING's "they always run there" strictly true
      - WHY: the intent left it as an open question, not part of the Approach
      - REASON: scope
    - [ ] D2 (builder round 1, default): Leave out a starting weight for the ~20 s install on shard 1? Going ahead without it unless told otherwise.
      - OPTION: leave it out — `split()` knows only test seconds, and adding a guessed constant is configuration nobody measured
      - OPTION: add ~20 s to shard 1's starting load — better balance, since shard 1 also runs ruff; one more number to keep true
      - WHY: the Approach doesn't ask for it, and the measured times will show whether shard 1 is the slow one
      - REASON: scope
    c4b5465d File 2026-12-28-15, 2026-12-28-16, 2026-12-28-17, 2026-12-28-18
    417eb328 Close 646-check-runs-static-tests-first
    2a9a2b75 check.sh runs its static budget and shape tests first
     .github/workflows/gate.yml  | 10 ++++--
     docs/CONTRIBUTING.md        |  9 ++++--
     pyproject.toml              |  2 +-
     tests/remote_gate.py        | 21 ++++++++++--
     tests/test_board_browser.py | 46 +++++++++++++++++++++++---
     tests/test_remote_gate.py   | 78 ++++++++++++++++++++++++++++++++++++++++++++-
     6 files changed, 151 insertions(+), 15 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/653-chromium-on-the-browser-shard && git diff $(git merge-base HEAD main) -- .github tests/remote_gate.py tests/test_board_browser.py docs | head -300; ls .sdlc/work/653-chromium-on-the-browser-shard/reviews/round-1
Exit: 0
Output:
    -    sync_api = pytest.importorskip(
    -        "playwright.sync_api", reason="playwright isn't installed: uv sync --group dev"
    -    )
    +    try:
    +        from playwright import sync_api
    +    except ImportError:
    +        _missing("playwright isn't installed: uv sync --group dev")
         with sync_api.sync_playwright() as p:
             try:
                 browser = p.chromium.launch()
    @@ -72,7 +108,7 @@ def chromium():
                 # Headless runs its own build, so only a launch says whether the one it needs is here.
                 if "Executable doesn't exist" not in str(e):
                     raise
    -            pytest.skip(f"Chromium isn't installed: {INSTALL}")
    +            _missing(f"Chromium isn't installed: {INSTALL}")
             try:
                 yield browser
             finally:
    code.md

### Call 3

Command:
    grep -n "SHARD" .github/workflows/gate.yml | head; python3 - <<'E'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("rg","tests/remote_gate.py");m=importlib.util.module_from_spec(s);sys.modules["rg"]=m
    try:
      s.loader.exec_module(m)
    except Exception as e: print("load",e)
    import inspect;print(inspect.signature(m.split))
    f=[("tests/test_board_browser.py",10),("tests/a.py",1000),("tests/b.py",900),("tests/c.py",800)]
    print(m.split(f,4))
    print(m.split(f,4,times={"tests/test_board_browser.py":1.0,"tests/a.py":50,"tests/b.py":40,"tests/c.py":30}))
    E
    grep -rl "pytest.mark.browser\|pytestmark" tests | head
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_remote_gate.py tests/test_board_browser.py -k "browser or workflow or split or shard or timeout or step" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    79:        run: uv run --group dev python tests/remote_gate.py shard "$SHARD" 4
    load No module named 'failed_gate'
    Traceback (most recent call last):
      File "<stdin>", line 6, in <module>
    AttributeError: module 'rg' has no attribute 'split'
    tests/test_lifecycles.py
    tests/test_remote_gate.py
    tests/test_registry.py
    tests/test_resolve.py
    tests/test_factory_stop.py
    tests/remote_gate.py
    tests/test_board_browser.py
    tests/test_patch_round.py
    tests/test_failed_gate.py
    tests/test_factory_spike.py
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 52.11s

### Call 4

Command:
    cd tests && python3 - <<'E'
    import remote_gate as m
    f=[("tests/test_board_browser.py",10),("tests/a.py",1000),("tests/b.py",900),("tests/c.py",800)]
    print(m.split(f,4))
    print(m.split(f,4,times={"tests/test_board_browser.py":1.0,"tests/a.py":50,"tests/b.py":40,"tests/c.py":30}))
    E
    cd ..; grep -rl "mark.browser" tests
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 3, in <module>
    TypeError: split() missing 1 required positional argument: 'light'
    tests/test_remote_gate.py
    tests/remote_gate.py
    tests/test_board_browser.py

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/653-chromium-on-the-browser-shard/tests && python3 - <<'E'
    import remote_gate as m
    f=[("tests/test_board_browser.py",10),("tests/a.py",1000),("tests/b.py",900),("tests/c.py",800)]
    print(m.split(f,4,set()))
    print(m.split(f,4,{"tests/a.py"},times={"tests/test_board_browser.py":1.0,"tests/a.py":50,"tests/b.py":40,"tests/c.py":30}))
    print(m.split(f[1:],4,set()))
    E
Exit: 0
Output:
    [['tests/test_board_browser.py'], ['tests/a.py'], ['tests/b.py'], ['tests/c.py']]
    [['tests/test_board_browser.py'], ['tests/b.py'], ['tests/c.py'], ['tests/a.py']]
    [['tests/a.py'], ['tests/b.py'], ['tests/c.py'], []]

