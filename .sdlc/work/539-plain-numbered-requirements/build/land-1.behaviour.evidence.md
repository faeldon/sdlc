# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9f9c6c64-ace5-4c7f-ac93-1ef91eb40da5
Task: land-review

### Call 1

Command:
    cd .sdlc/work/539-plain-numbered-requirements; ls -R; cat intent.md spec.md; cat checks.md decisions.md; cat build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (7)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff eef6f3ad7a2129f52544bb1fe9de63b99be7397c...HEAD --stat; git diff eef6f3ad7a2129f52544bb1fe9de63b99be7397c...HEAD -- . ':(exclude).sdlc/work'
Exit: 0
Output:
     .../build/round-2.files                            |    9 +
     .../build/round-2.gate.md                          |   98 ++
     .../build/round-2.md                               |   41 +
     .../539-plain-numbered-requirements/decision.md    |   49 +
     .../539-plain-numbered-requirements/decisions.md   |    9 +
     .../539-plain-numbered-requirements/entries.md     |   20 +
     .../539-plain-numbered-requirements/findings.md    |   74 ++
     .../work/539-plain-numbered-requirements/intent.md |  120 ++
     .../work/539-plain-numbered-requirements/notes.md  |    6 +
     .sdlc/work/539-plain-numbered-requirements/plan.md |   49 +
     .../reviews/round-1/behaviour.md                   |   26 +
     .../reviews/round-1/code.md                        |   10 +
     .../reviews/round-1/docs.md                        |   21 +
     .../reviews/round-1/verified.md                    |   16 +
     .../reviews/round-2/behaviour.md                   |   22 +
     .../reviews/round-2/code.md                        |   18 +
     .../reviews/round-2/docs.md                        |   19 +
     .../reviews/round-2/verified.md                    |   18 +
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements; git diff eef6f3ad7a2129f52544bb1fe9de63b99be7397c...HEAD -- . ':(exclude).sdlc/work'
Exit: 0
Output:
    <persisted-output>
    Output too large (42.2KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-539-plain-numbered-requirements/9f9c6c64-ace5-4c7f-ac93-1ef91eb40da5/tool-results/b9s13lc42.txt

    Preview (first 2KB):
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 47e3282e..ed14169f 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -81,7 +81,7 @@ graph LR
     - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `change
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
     - **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`).
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/.sdlc/work/539-plain-numbered-requirements; cat reviews/round-2/behaviour.md findings.md decision.md build/patch-1.md
Exit: 0
Output:
    **Where the fix sits:** I put it in `REQ_LABEL`, not as a separate check inside `_plain_section()`. That pattern decides both which `<n>.` lines count as `R<n>` items and what an edit takes off the person's words. With both in one place, th

    **Tests**
    - **Reading test:** I added `1. **R1. Saving.** …`.
    - **Edit-words test:** I added `**R2. The list** reads well.`, plus `R2. **R2. The list** reads well.` and `**R2.5 is** the least ratio.`
    - **Seen failing first:** the first three failed before the fix. The `**R2.5 is**` case passed already and is there as a guard.

    **Broken run:** I removed the bold-title and digit rules from `REQ_LABEL` together.
    - The new reading case and both `**R2. The list**` cases went red on their assertions, as did the existing `R2.5 is the least ratio.` case.
    - The `**R2.5 is**` case stayed green, because this break also removed the bold form it guards. The digit rule is therefore proved by the unbolded case only.
    - I then restored the code.

    `plan.md` now describes the rule. The two unticked D2 lines in `notes.md` describe the fault fixed here; I left them as they were. I raised no new decisions.

    ## Evidence

    ```
    $ uv run --group dev pytest -q -n 2 tests/test_factory_loop.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    ```

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements; git diff eef6f3ad7a2129f52544bb1fe9de63b99be7397c...HEAD -- plugins/factory/scripts plugins/factory/skills scripts
Exit: 0
Output:
    +question.

     ## An effect that belongs to another step

    @@ -157,11 +157,12 @@ uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --cl
     ```

     **For a change**, `Write` the check and name files, the changed one as approved and the unchanged one
    -empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank stays; `none`
    -unranks the line:
    +empty (both, for a new rank alone), a cleared one empty too, then run this, leaving out `--rank`
    +when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed
    +changed to `none`, its `<part>` being `check` or `name`, and leave it out when there is none:

     ```bash
    -uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <part>
     ```

     **For a close**, there is no file to write:

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements; git diff eef6f3ad7a2129f52544bb1fe9de63b99be7397c...HEAD -- tests; grep -n "^def requirement_items\|^def move_spec\|^def amend_spec\|^def rewrite_spec\|^def cmd_verdicts\|^def cmd_instruct\|^def parse_spec" plugins/factory/scripts/factory.py
Exit: 0
Output:
    +        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    +    before = _bytes(root)
    +    code, out = _set(capsys, tree, ident, None, part)
    +    assert code == 1 and why in out["refusals"][0], out
    +    assert _bytes(root) == before and (path is None or path.exists())
    +
    +
     # ---------------------------------------------------------------- R5: closing by the person


    3392:def amend_spec(text: str, words: str, decision: str) -> tuple[str, str] | None:
    3441:def requirement_items(text: str) -> list[dict]:
    3478:def move_spec(text: str, requirement: str, decision: str) -> str | None:
    3502:def rewrite_spec(
    4877:def cmd_verdicts(
    7715:def cmd_instruct(root: Path, names: str | None, rank: str | None, clarified: bool = False) -> int:
    7767:def cmd_instruct_set(root: Path, ident: str, rank: str | None, clear: tuple[str, ...] = ()) -> int:
    7814:def cmd_instruct_hook(root: Path) -> int:
    7853:def cmd_instruct_close(root: Path, ident: str) -> int:
    7876:def cmd_instruct_list(root: Path) -> int:

### Call 7

Command:
    mkdir -p "${TMPDIR:-/tmp}/beh539l1" && cat > "${TMPDIR:-/tmp}/beh539l1/e2e.py" <<'EOF'
    """Read-only: old vs new reader over history, and each edit on real plain specs."""
    import importlib.util, subprocess, sys, types
    from pathlib import Path

    repo = Path.cwd()
    out = Path(sys.argv[1])
    BASE = "eef6f3ad7a2129f52544bb1fe9de63b99be7397c"

    def git(*a):
        return subprocess.run(["git", *a], capture_output=True, encoding="utf-8", errors="replace", check=True).stdout

    def load(name, path):
        s = importlib.util.spec_from_file_location(name, path)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
        return m

    new = load("factory_new", repo / "plugins/factory/scripts/factory.py")
    metrics = load("metrics_x", repo / "scripts/metrics.py")
    # The base's reader alone: its two regexes and requirement_items.
    src = git("show", f"{BASE}:plugins/factory/scripts/factory.py")
    ns = dict(vars(new))
    import ast
    for node in ast.parse(src).body:
        names = [t.id for t in getattr(node, "targets", []) if isinstance(t, ast.Name)]
        if (names and names[0] in ("REQ_ITEM_RE", "ITEM_START_RE", "HEADING_LINE_RE")) or getattr(node, "name", "") == "requirement_items":
            exec(compile(ast.Module([node], []), "base", "exec"), ns)
    old = ns["requirement_items"]

    objs = {}
    for line in git("log", "--all", "--no-renames", "--raw", "--no-abbrev", "--format=", "--", "*/spec.md", "spec.md").splitlines():
        if line.startswith(":"):
            meta, path = line.split("\t", 1)
            sha = meta.split()[3]
            if set(sha) != {"0"} and "work/" in path:
                objs[sha] = path
    key = lambda items: [(x["id"], x["start"], x["end"], x["prefix"], x["text"]) for x in items]
    had = differ = plain = mismatch = fail = 0
    for sha, path in objs.items():
        text = git("cat-file", "blob", sha)
        was, now = old(text), new.requirement_items(text)
        if was:
            had += 1
            if key(was) != key(now):
                differ += 1
                print("DIFFERS", sha[:10], path, len(was), len(now))
        elif now:
            plain += 1
            ids = [x["id"] for x in now]
            if ids != list(metrics.requirements(text)):
                mismatch += 1
                print("METRICS", sha[:10], path, ids, list(metrics.requirements(text)))
            for x in now:
                if x["moved"] or x["dropped"] or ids.count(x["id"]) != 1:
                    continue
                results = {
                    "move": new.move_spec(text, x["id"], "D9"),
                    "change": new.rewrite_spec(text, x["id"], "change", "It reads well.", "D9"),
                    "drop": new.rewrite_spec(text, x["id"], "drop", None, "D9"),
                    "add": new.amend_spec(text, "It keeps the date.", "D9")[0],
                }
                for kind, got in results.items():
                    after = [y["id"] for y in new.requirement_items(got)] if got else None
                    want = ids + [f"R{1 + max(int(i[1:]) for i in ids)}"] if kind == "add" else ids
                    if after != want:
                        fail += 1
                        print("EDIT", kind, sha[:10], path, x["id"], after)
    print(f"spec blobs {len(objs)}; with R<n> items {had}, read differently {differ}; plain {plain}, unlike metrics {mismatch}; failed edits {fail}")

    spec = "# 1\n\n## Requirements\n\n1. **Saving.** Keeps a draft.\n2. The list reads well on a phone,\n   judged by eye.\n3. Nothing else changes.\n\n## Verification\n\n- tests\n"
    print("--- change ---"); print(new.rewrite_spec(spec, "R2", "change", "R2. The list reads well on a tablet.", "D1"))
    print("--- drop ---"); print(new.rewrite_spec(spec, "R2", "drop", None, "D2"))
    print("--- add ---"); print(new.amend_spec(spec, "A draft keeps its date.", "D3"))
    print("--- move ---"); print(new.move_spec(spec, "R2", "D4"))
    EOF
    uv run --group dev python "${TMPDIR:-/tmp}/beh539l1/e2e.py" "${TMPDIR:-/tmp}/beh539l1"
Exit: 0
Output:
    ## Verification

    - tests

    --- add ---
    ('# 1\n\n## Requirements\n\n1. **Saving.** Keeps a draft.\n2. The list reads well on a phone,\n   judged by eye.\n3. Nothing else changes.\n4. A draft keeps its date. (added by D3)\n\n## Verification\n\n- tests\n', 'R4')
    --- move ---
    # 1

    ## Requirements

    1. **Saving.** Keeps a draft.
    2. Moved to Verification by D4: the person checks it, not the factory.
    3. Nothing else changes.

    ## Verification

    - tests

    - R2 (moved by D4), the person's to check: The list reads well on a phone, judged by eye.

### Call 8

Command:
    git cat-file blob 3b86bf645e | grep -n -E "^## |^[0-9]+\. |R7" | head -50
Exit: 0
Output:
    14:## Requirements
    16:1. `sdlc.py retro` prints a new top-level `architecture` block; every other key keeps its shape and
    18:2. **Size per change.** Each closed change in `changes` gains `added`, `deleted` and `by_kind`
    23:3. **Kinds.** A path is `tests` when a directory in it is `test`, `tests`, `spec` or `__tests__`,
    29:4. **Hotspots.** `architecture.hotspots`: the 10 files touched by the most landed changes in the
    33:5. **Look-back.** Hotspots and co-change read the last 30 closed changes on the base branch's
    36:   R7) stay on the retrospective's window.
    37:6. **Co-change.** `architecture.co_change`: up to 10 pairs of files touched together by 3 or more
    41:7. **Largest.** `architecture.largest`: the 10 largest text files on the base branch by lines,
    45:8. **Suite and totals.** `architecture.totals`: `files` and `lines` per kind on the base branch now
    48:9. **Host indicators.** `retro.indicators`, a new list of commands, unset by default, each run
    51:10. **Bounded.** `architecture` holds no per-file row beyond its capped lists: a test on a fixture
    53:11. **Home.** The counting lives in a new `scripts/indicators.py`: pure functions over git's output
    57:12. **Config.** `test_paths`, `doc_paths` and `indicators` join `CONFIG_KEYS["retro"]` and
    60:13. **The skill reads them.** `/sdlc:retro`'s Step 0 describes `architecture`; its architecture pass
    65:14. **Docs.** `docs/REFERENCE.md` documents the three keys in its config block and the
    69:## Design
    92:## Contracts touched
    107:## Alternatives rejected
    121:## Verification

### Call 9

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_loop.py -k "plain or wrapped or amend or rewrite or move or unread" tests/test_supervisor.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 57.43s

### Call 10

Command:
    uv run --group dev pytest -q -n 2 tests/test_supervisor.py tests/test_skills.py -k "clear or set or instruct or forms or flag"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 6.59s

### Call 11

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py instruct --help
Exit: 0
Output:
    usage: factory.py instruct [-h] [--close S<n> | --list | --set S<n> | --hook]
                               [--names NAMES] [--rank RANK]
                               [--clear {check,name}] [--clarified]

    options:
      -h, --help            show this help message and exit
      --close S<n>          close an open line, as the person says
      --list                print the open lines, writing nothing
      --set S<n>            re-rank a line, or change its check words or name
      --hook                after a context summary: point the session back to
                            prompts/orienting.md and the open lines, writing
                            nothing
      --names NAMES         the change numbers or seed ids it names, comma-
                            separated (optional)
      --rank RANK           1 at the top; with --set, `none` unranks it
      --clear {check,name}  with --set, the part to set to none; give it twice for
                            both
      --clarified           the words file holds a text the person approved as
                            shown, and .sdlc/reports/instruction-from.md their own
                            words

### Call 12

Command:
    ls .sdlc/work/539-plain-numbered-requirements/build/ .sdlc/work/539-plain-numbered-requirements/checks.md; grep -n -A10 "^## Attempt" .sdlc/work/539-plain-numbered-requirements/build/round-1.gate.md | head -20; grep -n -i "R<k>\|numbered\|--clear" plugins/factory/README.md docs/REFERENCE.md | head -30; git status --short | head
Exit: 0
Output:
    plugins/factory/README.md:1130:  build/round-<N>.directed.md   DIRECTED: lines, each direction (R<k>) or answer asked again
    plugins/factory/README.md:1202:  build/round-<N>.restart.md    RESTART: decision-<n>.md, and WORDS: R<k> with your words: round N
    plugins/factory/README.md:1621:  rebase, which no build round sees, and a Tier 1 has no numbered requirements to read tests
    plugins/factory/README.md:1636:waited out (`park --wait`) or cleared past its deadline (`park --clear`); a Tier 1 change upgraded
    plugins/factory/README.md:1695:The park (the host's busy answer, `runs/parked.md`, `park --wait` and `park --clear`) and `ready`'s
    docs/REFERENCE.md:446:- the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
    docs/REFERENCE.md:471:- **A change is numbered before it is proposed,** so two proposed at once can hold the same register
    docs/REFERENCE.md:502:same commit starts by saying so. A no, or `sdlc.py review-pr --clear <n>`, removes what was read. It
    docs/REFERENCE.md:834:  numbered requirement under `## Requirements`; its `plan.md` once its stage owes one (from
    docs/REFERENCE.md:1380:(`T2`), its requirements (a Tier 2's numbered in a filled `spec.md`, a Tier 1's top-level
    docs/REFERENCE.md:2863:  winning per field; `--clear check` or `--clear name`, or both, gives that part as null, refused
    docs/REFERENCE.md:2905:- **Requirements added.** At Tier 2, a direction asking for what no numbered requirement covers
    docs/REFERENCE.md:2908:  to `spec.md`'s `## Requirements`, `R<k>. <words> (added by D<n>)`, editing nothing else, before
    docs/REFERENCE.md:2909:  the builder resumes. A spec with no `R<n>` item, its requirements numbered `1.`, `2.`, reads each
     M .sdlc/work/539-plain-numbered-requirements/runs/land-step.md
     M .sdlc/work/539-plain-numbered-requirements/runs/machine-use.jsonl
     M .sdlc/work/539-plain-numbered-requirements/runs/machine-waits.jsonl
     M .sdlc/work/539-plain-numbered-requirements/runs/reviewer-behaviour.sessions
     M .sdlc/work/539-plain-numbered-requirements/runs/session-start.jsonl
    ?? .sdlc/work/539-plain-numbered-requirements/runs/land-times.jsonl

### Call 13

Command:
    cd .sdlc/work/539-plain-numbered-requirements 2>/dev/null; cat runs/land-step.md; ls -lt build/*.gate.md accept* land* reviews/land-1 2>/dev/null; head -20 build/patch-1.gate.md; git log --oneline -3
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Worktree: 4576f872091c81a5a9dff0145695f02a69142c4e
    Changed: e1c48fad9a41d0b4edf04fe96a6d5684f8f78bdf7de779e12188bc3b2100f9e2
    Build: 8823bf8a526455ad
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 365.0
    Waited: 221.3
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
    82a8eb07 The factory edits a spec whose requirements are numbered 1., 2., …
    eef6f3ad File 2026-12-23-17
    8dade6a3 Close 540-fenced-prompts-arent-a-scaffold

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements && uv run --group dev python "${TMPDIR:-/tmp}/beh539l1/e2e.py" "${TMPDIR:-/tmp}/beh539l1"
Exit: 0
Output:
    ## Verification

    - tests

    --- add ---
    ('# 1\n\n## Requirements\n\n1. **Saving.** Keeps a draft.\n2. The list reads well on a phone,\n   judged by eye.\n3. Nothing else changes.\n4. A draft keeps its date. (added by D3)\n\n## Verification\n\n- tests\n', 'R4')
    --- move ---
    # 1

    ## Requirements

    1. **Saving.** Keeps a draft.
    2. Moved to Verification by D4: the person checks it, not the factory.
    3. Nothing else changes.

    ## Verification

    - tests

    - R2 (moved by D4), the person's to check: The list reads well on a phone, judged by eye.

