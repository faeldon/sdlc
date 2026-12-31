# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4e019594-927f-4896-8fa5-7e4e2ef71b9b
Task: review

### Call 1

Command:
    cd .sdlc/work/807-register-copy-keeps-every-update && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git diff --stat 36059f8649d8e4c4e699e0d7a31e15b6f4fdd8c2 HEAD
Exit: 0
Output:
    Remote: round_remote
    Build: d41fb95ea8d676ab
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 373.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:survey
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/807-register-copy-keeps-every-update && grep -qzE 'reads[[:space:]]+it[[:space:]]+four[[:space:]]+ways' scripts/trackers/github.py; echo $?; grep -n -B2 -A3 'four' scripts/trackers/github.py | head -30; git diff 36059f8 HEAD --stat | tail -15; grep -n "_lock\|def _touched\|def _wrote\|def _is_number\|def _register_lock" scripts/register_github.py | head -30
Exit: 0
Stages: 0 0
Output:
    0
    1169-    def issue(self, number: int) -> tuple[dict | None, str | None]:
    1170-        """Issue `number` as GitHub has it now, in any state, as `_holder()` gives one: (issue,
    1171:        None), or (None, why). Read-only. The register reads it four ways: an issue someone filed,
    1172-        before it holds an entry there (`filed()`, 585); whether a write recorded as made landed,
    1173-        where the listing doesn't show it (`_shown()`, 737); whether a post recorded as sent
    1174-        landed (`_post_once()`, 737); and each issue a write touched lately, in a lagging
    40:  it under `REGISTER_LOCK` (807, `_copy_lock()`), never around a call to GitHub, so two at once
    116:# What `_copy_lock()` locks (807), beside the copy: a write with no WAIT, state like the main lock.
    193:def _copy_lock(home: Path):
    196:    `_main_lock()`, which close holds through its GitHub writes. A lock file that can't be had
    205:        sdlc.closing._lock(fd)
    244:        with suppress(OSError), _copy_lock(home):
    264:    with suppress(OSError), _copy_lock(home):
    273:def _wrote(kept: dict) -> dict[str, str]:
    286:def _touched(home: Path, *numbers: int | None) -> None:
    294:    with suppress(OSError), _copy_lock(home):

### Call 3

Command:
    grep -qzE 'listing.s[[:space:]]+place[[:space:]]+[(]`fresh[(][)]`,[[:space:]]+783[)]' scripts/trackers/github.py; echo $?; grep -cF 'reads it three ways' scripts/trackers/github.py
    git diff 36059f8 HEAD --stat -- . ':!.sdlc' | tail -12
    export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_register_github.py tests/test_setup_lifecycle.py -k "copy or lock or uninstall or guide or digit or superscript or wrote or sends" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    0
    0
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 69.91s (0:01:09)

### Call 4

Command:
    d=$(mktemp -d) && cd $d && git init -q . && mkdir docs .sdlc && printf '@docs/GUIDE.md\n' > CLAUDE.md && grep -n "def guide_passage" -A25 <path-to-clone>/.claude/worktrees/807-register-copy-keeps-every-update/scripts/sdlc.py | head -40; cd <path-to-clone>/.claude/worktrees/807-register-copy-keeps-every-update; uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "import" 2>&1 | tail -3
Exit: 0
Output:
    16465-    cfg = {section: dict(keys) for section, keys in CONFIG_KEYS.items()}
    16466-    data, _ = _config_data(root)
    16467-    _apply_config(cfg, data or {})
    16468-    named = (data or {}).get("docs")
    16469-    docs = cfg["docs"]
    16470-    policy = _policy_doc(root, docs["policy"], isinstance(named, dict) and "policy" in named)
    16471-    guides = list(dict.fromkeys(p for p in (policy, *GUIDE_FILES) if p))
    16472-    imports = {rel: _guide_imports(root, rel) for rel in guides if (root / rel).is_file()}
    16473-    read = [rel for g in guides for rel in (imports.get(g) or [g])]
    16474-    present = None
    16475-    for rel in dict.fromkeys(read):
    16476-        try:
    16477-            text = (root / rel).read_text(encoding="utf-8")
    16478-        except (OSError, ValueError):
    16479-            continue
    16480-        if any(PASSAGE_RE.search(line) for line in text.splitlines()):
    16481-            present = Path(rel).as_posix()
    16482-            break
    .                                                                        [100%]
    1 passed, 90 deselected in 0.14s

