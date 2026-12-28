# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 09511a39-a43e-421c-a26a-ab6950466e18
Task: land-review

### Call 1

Command:
    cat .sdlc/work/653-*/intent.md; ls .sdlc/work/653-*/ .sdlc/work/653-*/build; git diff 2d738c9bcb404be26569f4ce1e35f0580e711fbf...HEAD --stat
Exit: 0
Output:
     .../runs/machine-use.jsonl                         |  76 ++++
     .../runs/machine-waits.jsonl                       |  11 +
     .../runs/marshal-1.checked.md                      |   5 +
     .../runs/marshal-1.md                              |  14 +
     .../runs/marshal.sessions                          |   1 +
     .../653-chromium-on-the-browser-shard/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../runs/session-start.jsonl                       |  14 +
     .../653-chromium-on-the-browser-shard/runs/step.md |   6 +
     docs/CONTRIBUTING.md                               |   9 +-
     pyproject.toml                                     |   2 +-
     tests/remote_gate.py                               |  21 +-
     tests/test_board_browser.py                        |  83 +++-
     tests/test_remote_gate.py                          |  78 +++-
     53 files changed, 1623 insertions(+), 15 deletions(-)

### Call 2

Command:
    git diff 2d738c9...HEAD -- .github pyproject.toml tests/remote_gate.py tests/test_board_browser.py docs; cat .sdlc/work/653-*/build/round-2.gate.md .sdlc/work/653-*/build/land-2.gate.md | head -60; ls .sdlc/work/653-*/checks.md
Exit: 1
Output:
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (18)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/653-chromium-on-the-browser-shard. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        About these checks:

    (eval):1: no matches found: .sdlc/work/653-*/checks.md

### Call 3

Command:
    git diff 2d738c9...HEAD -- tests/remote_gate.py; SDLC_CPUS=2 uv run --group dev pytest -q -p no:cacheprovider tests/test_remote_gate.py tests/test_board_browser.py -k "browser or split or chromium or workflow or required or install" 2>&1 | tail -8
    python3 - <<'E'
    import sys;sys.path.insert(0,'tests')
    import remote_gate as r
    print(r.BROWSER_FILES, r.BROWSER_SHARD)
    E
Exit: 0
Output:
             at = min(range(n), key=lambda i: (loads[i], i))
             shards[at].append(path)
    @@ -325,11 +340,13 @@ def shard_command(
         i: int, n: int, root: Path, env: dict[str, str], ids: list[str] | None = None
     ) -> tuple[list[str], dict]:
         """Shard `i` of `n`'s test files in `root`, split by the times the scratch commit carries at
    -    `TIMES_PATH` (576), and the environment its pytest runs under: `SDLC_CHANGED` from `CHANGED`
    +    `TIMES_PATH` (576), and the environment its pytest runs under: `SDLC_BROWSER=required`, so a
    +    browser test with no Chromium fails rather than skips (653); `SDLC_CHANGED` from `CHANGED`
         and `CHANGED_SET`, or unset; and with a bisect's `ids`, `SDLC_FAILED_IDS` holding them, one a
         line (572 R12)."""
         changed = _changed_of(env)
         run_env = {k: v for k, v in env.items() if k not in ("SDLC_CHANGED", IDS_ENV)}
    +    run_env[BROWSER_ENV] = "required"
         if changed is not None:
             run_env["SDLC_CHANGED"] = changed
         if ids:
    ...................................                                      [100%]
    35 passed, 116 deselected in 83.08s (0:01:23)
    ('tests/test_board_browser.py',) 1

### Call 4

Command:
    grep -n "SHARD" .github/workflows/gate.yml
Exit: 0
Output:
    51:      SHARD: ${{ matrix.shard }}
    69:        run: if [ "$SHARD" = 1 ]; then uv run --group dev playwright install --with-deps --only-shell chromium; fi
    75:        run: if [ "$SHARD" = 1 ]; then uv run --group dev ruff check --output-format concise .; fi
    77:        run: if [ "$SHARD" = 1 ]; then uv run --group dev ruff format --check .; fi
    79:        run: uv run --group dev python tests/remote_gate.py shard "$SHARD" 4

