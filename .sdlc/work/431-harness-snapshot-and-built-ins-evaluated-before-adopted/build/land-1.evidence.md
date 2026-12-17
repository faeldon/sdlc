# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: aadcc2ca-603b-456f-abf1-eefa871a689a
Task: train-resolve

### Call 1

Command:
    git status --short | head -30; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' .sdlc/setup.json docs/REFERENCE.md tests/test_retro.py
Exit: 0
Output:
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/builder.sessions
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/costs.jsonl
    AM .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/land-step.md
    AM .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/land-times.jsonl
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/machine-use.jsonl
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/machine-waits.jsonl
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/mend-causes
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/mended
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/reviewer-behaviour.sessions
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/reviewer-code.sessions
    A  .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/reviewer-docs.sessions
    .sdlc/setup.json:59:<<<<<<< HEAD
    .sdlc/setup.json:61:=======
    .sdlc/setup.json:63:>>>>>>> cb325e61 (The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it)
    docs/REFERENCE.md:568:<<<<<<< HEAD
    docs/REFERENCE.md:582:=======
    docs/REFERENCE.md:609:>>>>>>> cb325e61 (The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it)
    tests/test_retro.py:7209:<<<<<<< HEAD
    tests/test_retro.py:7634:=======
    tests/test_retro.py:7877:>>>>>>> cb325e61 (The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it)

### Call 2

Command:
    sed -n 55,66p .sdlc/setup.json; sed -n 560,612p docs/REFERENCE.md; sed -n 7200,7215p tests/test_retro.py; sed -n 7628,7640p tests/test_retro.py; sed -n 7870,7880p tests/test_retro.py
Exit: 0
Output:
        simplicity = _part(_report(root), "Simplicity")
        assert "Repeat patches, a path 3 or more changes touched within 7 days: 1 of 3." in simplicity
        assert "- `src/drafts.py`: 001-patch-1, 002-patch-2, 003-patch-3, over 4 days" in simplicity
        assert "Rework chains of two links or more: 0 of 3." in simplicity
        assert "| Rules | At start | At end | Added | Removed |" in simplicity
    =======
    # ---------------------------------------------------------------- what Claude Code offers (431)


    def _snap(root: Path, day: str, *, claude: str = "2.1.300", cli=("mcp", "plugin"),
              flags=("--print",), session: dict | None = None, plugins=None, raw: str | None = None,
              ) -> None:  # fmt: skip
        proposal of an adopt."""
        root = _own_plugin(tmp_path)
        _snap(root, "2026-12-01", flags=("--worktree",))
        h = _harness(root)
        assert h["wraps"] == [{"feature": "worktree", "built_in": "flag:--worktree", "present": True,
                               "elsewhere": "unmeasured"}]  # fmt: skip
        assert "adopt" not in json.dumps(h).lower()
    >>>>>>> cb325e61 (The retrospective notices what Claude Code added, and each overlap is evaluated before sdlc adopts it)

### Call 3

Command:
    git show 9ab5d945 --stat | grep -v '.sdlc/work'; git show 9ab5d945 -- .sdlc/setup.json guide | head -60; git diff HEAD --stat -- guide defaults | tail -5; grep -n 'record' docs/CONTRIBUTING.md | head -5
Exit: 0
Output:
    +**What Claude Code adds.** Claude Code keeps adding built-ins that overlap what the plugin builds,
    +and what an install offers varies by plan, policy, region and provider. `sdlc.py harness` records
    +this install's (free; `--probe` adds one paid session's built-ins), and the retrospective lists
    +what appeared or went between snapshots. An overlap is never swapped in: it is evaluated as an
    +ordinary change that baselines both sides on the same inputs, for cost (tokens and dollars, from
    +the figures already recorded), behaviour (whether the built-in fits what the plugin's agents and
    +skills rely on: evidence, verdict and decision lines, worktrees) and availability. It ends one of
    +three ways. **Adopt** when the built-in passes and is available wherever hosts run: ours is
    +removed and the minimum Claude Code version pinned. **Wrap** when it passes but availability
    +varies: the built-in where the install's snapshot shows it present, ours as the fallback, chosen
    +by presence and never by guessing plan or region, both paths tested, and the feature's marker set
    +to `wrap`. **Keep** when it doesn't earn the switch: the marker set to `keep`. The retrospective
     guide/process.md | 14 ++++++++++++++
     1 file changed, 14 insertions(+)
    190:A reported bug is an issue too. `/sdlc:triage` records it and labels it `triaged`; label it by
    290:`closed_by()`). Close is the exception: once a change has landed, its record step marks issues
    293:the tracker has it. Core says what the repo records about each issue
    294:(`recorded_issues()`); these only read the tracker or set what core says, and each that writes
    300:- `dangling(recorded)`: the open issues marked triaged whose numbers `recorded` doesn't hold, as

### Call 4

Command:
    python3 - <<'E'
    import re
    def res(p, mode):
        t=open(p,newline='').read()
        m=re.search(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n',t,re.S)
        a,b=m.group(1),m.group(2)
        new={'head':a,'both':a+"\n\n"+b if mode=='both' else a}[mode]
        open(p,'w',newline='').write(t[:m.start()]+new+t[m.end():])
    res('.sdlc/setup.json','head'); res('docs/REFERENCE.md','head'); res('tests/test_retro.py','both')
    E
    git diff 9ab5d945~1 9ab5d945 -- docs/REFERENCE.md | head -90; grep -n '^# ------' tests/test_retro.py | sed -n '/by_hand\|stages run by hand\|what Claude/p'; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head
Exit: 0
Output:
    +`Specified:` (kind `cli`, `flag`, `tool`, `command` or `agent`; state `unevaluated`, `keep` or
    +`wrap`), with its `feature`, `built_in`, `state` and `present` (null when the newest snapshot has
    +no such kind), and `propose: "Evaluate <kind>:<name> against <feature>"` for each `unevaluated`
    +one present that no register entry's `Evaluates: <kind>:<name> against <feature>` line already
    +names; `wraps` lists each `wrap` with `present` here and `elsewhere: unmeasured`. In every other
    +repo both are `unmeasured`.
    +
     `sdlc.py retro`'s `scorecard` is that table: `rows`, each with its `pillar` (Speed, Quality,
     Autonomy, Cost, Simplicity), `role` (`headline` or `guardrail`), `figure`, `unit`, `value`, `n`,
     `last`, `trend` and `note`, and `since`. Each row's value is a figure another block already gives,
    {
      "base": "manifest",
      "version": {
        "manifest": "1.15.0",
        "plugin": "1.15.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [
        {

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | grep -n -i -B3 -A6 'process\|guide' | head -40; grep -c '^<<<<<<<\|^>>>>>>>' .sdlc/setup.json docs/REFERENCE.md tests/test_retro.py
Exit: 0
Output:
    17-  ],
    18-  "docs": {
    19:    "process": {
    20-      "path": ".sdlc/SDLC.md",
    21-      "layout": "answers",
    22:      "guide": "<path-to-clone>/.claude/worktrees/431-harness-snapshot-and-built-ins-evaluated-before-adopted/guide/process.md"
    23-    },
    24-    "review": {
    25-      "path": ".sdlc/REVIEW.md",
    26-      "layout": "answers",
    27:      "guide": "<path-to-clone>/.claude/worktrees/431-harness-snapshot-and-built-ins-evaluated-before-adopted/guide/review.md"
    28-    },
    29-    "product": {
    30-      "path": ".sdlc/PRODUCT.md",
    31-      "default": "PRODUCT.md",
    32-      "classes": {
    33-        "edited": [
    .sdlc/setup.json:0
    docs/REFERENCE.md:0
    tests/test_retro.py:0

### Call 6

Command:
    grep -n 'sha256:' scripts/sdlc.py | head; 
Exit: 0
Output:
    2938:# A git object id, sha1 or sha256: what `spec_hash:` must hold before it is handed to git.
    7638:    return "sha256:" + hashlib.sha256(squeezed.encode("utf-8")).hexdigest()[:16]

### Call 7

Command:
    sed -n 7625,7638p scripts/sdlc.py
Exit: 0
Output:
        seen: Counter[str] = Counter()
        out = []
        for key, lines in units:
            seen[key] += 1
            out.append((key if seen[key] == 1 else f"{key} ({seen[key]})", "\n".join(lines)))
        return out if out[0][1].strip() else out[1:]


    def unit_hash(text: str) -> str:
        """A block's hash, blind to trailing spaces and to how many blank lines separate things, so
        reflowing a doc's whitespace isn't drift."""
        lines = [line.rstrip() for line in text.strip("\n").splitlines()]
        squeezed = re.sub(r"\n{3,}", "\n\n", "\n".join(lines))
        return "sha256:" + hashlib.sha256(squeezed.encode("utf-8")).hexdigest()[:16]

### Call 8

Command:
    python3 - <<'E'
    import hashlib,re
    t=open('guide/process.md',encoding='utf-8').read()
    lines=[l.rstrip() for l in t.strip("\n").splitlines()]
    s=re.sub(r"\n{3,}","\n\n","\n".join(lines))
    print(hashlib.sha256(s.encode()).hexdigest()[:16])
    E
    git show 9ab5d945:guide/process.md | python3 -c "
    import sys,hashlib,re
    t=sys.stdin.read();lines=[l.rstrip() for l in t.strip('\n').splitlines()]
    print(hashlib.sha256(re.sub(r'\n{3,}','\n\n','\n'.join(lines)).encode()).hexdigest()[:16])"
Exit: 0
Output:
    4aed7432378f4890
    d6282c759d6f1f25

### Call 9

Command:
    sed -i.bak 's/sha256:1fe5f16790eb0ebb/sha256:4aed7432378f4890/' .sdlc/setup.json; rm .sdlc/setup.json.bak; git status --short | grep -v '^A  \|^AM'; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -12
Exit: 0
Output:
    M  scripts/retro.py
    M  scripts/sdlc.py
    M  skills/retro/SKILL.md
    M  tests/test_feature_map.py
    UU tests/test_retro.py
    M  tests/test_skills.py
    ?? .sdlc/work/431-harness-snapshot-and-built-ins-evaluated-before-adopted/runs/resolver.sessions
    {
      "base": "manifest",
      "version": {
        "manifest": "1.15.0",
        "plugin": "1.15.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
    [This command modified 1 file you've previously read: .sdlc/setup.json. Call Read before editing.]

### Call 10

Command:
    uv run --group dev pytest -q -n 2 tests/test_retro.py tests/test_harness.py tests/test_feature_map.py 2>&1 | tail -8
Exit: 0
Output:
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E               TypeError: _names() takes 2 positional arguments but 4 were given

    scripts/retro.py:5298: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_memo_changes_no_figure - TypeError: _nam...
    FAILED tests/test_retro.py::test_git_reads_grow_by_at_most_the_bound_per_change
    2 failed, 413 passed in 130.85s (0:02:10)

### Call 11

Command:
    sed -n 5285,5300p scripts/retro.py; grep -n 'def _names' scripts/retro.py; grep -n '_names(' scripts/retro.py | head -20
Exit: 0
Output:
            paths = known if any(b["paths"] is not None for b in row["escaped"]) else None
            seen = review(name)
            marked = []
            for f in seen["findings"]:
                # Named by any of the change's escaped bugs; unknown while one couldn't be read.
                said = [_names(f, text, bug_id, name) for bug_id, text in texts[name]]
                names = True if True in said else None if None in said else False
                marked.append({**f, "on_paths": _on_paths(f["evidence"], paths), "names": names})
    5572:def _names(finding: dict, bug_text: str | None, bug_id: str | None, change: str) -> bool | None:
    6304:def _names(snapshot: dict | None, kind: str) -> set[str] | None:
    5257:    # Each escaped bug's own text, for `_names()`: an open one's from the register now, a fixed
    5298:            said = [_names(f, text, bug_id, name) for bug_id, text in texts[name]]
    5568:    """`text` lower-cased with its whitespace runs made one space, as `_names()` compares."""
    5572:def _names(finding: dict, bug_text: str | None, bug_id: str | None, change: str) -> bool | None:
    6146:def _user_names() -> set[str]:
    6211:            return session_parts(event, today, _user_names())
    6304:def _names(snapshot: dict | None, kind: str) -> set[str] | None:
    6368:        names = _names(newest if part in HARNESS_CLI_KINDS else probed, part)
    6403:        now = _names(now_side, kind)
    6404:        old = _names(old_side, kind) if old_side is not None else now

