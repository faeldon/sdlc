# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 492473f1-d6af-487a-a829-ce5c2b35225d
Task: patch

### Call 1

Command:
    grep -n "def test_agents_md_architecture_stays_a_map" -A30 tests/*.py | head -50; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
    tests/test_feature_map.py-386-            blocks.append(block)
    tests/test_feature_map.py-387-            block = []
    tests/test_feature_map.py-388-    longest = max(blocks, key=len)
    tests/test_feature_map.py-389-    assert len(longest) <= MAP_BLOCK_LINES, (
    tests/test_feature_map.py-390-        f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
    tests/test_feature_map.py-391-        " where its pointer leads"
    tests/test_feature_map.py-392-    )
    tests/test_feature_map.py-393-    assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    tests/test_feature_map.py-394-
    tests/test_feature_map.py-395-
    tests/test_feature_map.py-396-# 507 R10: a constant a doc names, in backticks: an upper-case name with an underscore, with an
    tests/test_feature_map.py-397-# optional `module.` prefix.
    tests/test_feature_map.py-398-CONSTANT_SPAN = re.compile(r"`((?:[a-z_]+\.)?[A-Z][A-Z0-9]*_[A-Z0-9_]*)`")
    tests/test_feature_map.py-399-CONSTANT_DOCS = ("AGENTS.md", "docs/REFERENCE.md", "plugins/factory/README.md")
    tests/test_feature_map.py-400-SCRIPT_DIRS = (ROOT / "scripts", FACTORY / "scripts")
    tests/test_feature_map.py-401-# The names a doc may spell that no script does, each with why.
    tests/test_feature_map.py-402-NOT_IN_THE_SCRIPTS = {
    tests/test_feature_map.py-403-    "READS_CONFIG": "tests/test_skills.py's, the config keys each skill must name; AGENTS.md's "
    tests/test_feature_map.py-404-    "invariants point at it",
         400

### Call 2

Command:
    M=<path-to-clone>/AGENTS.md; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' $M | wc -l; diff <(awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' $M) <(awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md)
Exit: 0
Output:
    < (`closing._record_pr()`), under `_main_lock()`, of the named paths that changed and
    < `.sdlc/setup.json` alone, staged by literal pathspec, never the tree whole, and only paths
    < `setup_writable()` allows, never one under `work_rel()` (the register stays `inbox-commit`'s and
    < close's). Its subject is `SETUP_SUBJECTS`' and its message nothing else, no trailer; every refusal
    < is found before anything is staged, and a commit git refuses is unstaged again. It never pushes the
    < base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,
    < so it is no write before a WAIT. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.
    ---
    > `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false. The
    > `setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). Setup's one yes
    > also commits what it wrote, through `setup-commit` (`cmd_setup_commit()`): one commit on the base
    > branch in the main checkout, under `_main_lock()`, of the named paths that changed and
    > `.sdlc/setup.json` alone, and only paths `setup_writable()` allows, never one under `work_rel()`.
    > Its message is one of `SETUP_SUBJECTS`, no trailer; every refusal is found before anything is
    > staged. It never pushes and is never in `READ_ONLY`; its `--check`, run before the question, writes
    > nothing. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`): each key with the figures the
    > last `ARCH_LOOKBACK` changes hold for it, by git reads alone, no host command, nothing of the
    > factory's own, and it proposes nothing; the skill does. Its yes also files seeds, by `inbox-commit`
    > and before the config, so a key that needs host code never lands ahead of it. REFERENCE.md, *After
    > an update*; `cmd_record()`, `cmd_readiness()`.

### Call 3

Command:
    M=<path-to-clone>/AGENTS.md; grep -n '^\*\*Setup:' $M AGENTS.md; awk '/^\*\*Setup:/{f=1} f&&/^$/{exit} f' $M | cat -n
Exit: 0
Output:
       1 **Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
       2 writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so a
       3 block the host changed is never proposed. `status`'s setup nudge (`setup_nudge()`) runs `drift` only
       4 when the record is older than the plugin, and shows only while `drift_pending()`, the rule
       5 `complete` shares, so a release that changed nothing leaves no nudge and no record to write.
       6 `breaking` is only what the plugin would now misread: rename or drop a config key, or make the
       7 script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
       8 same change. `git.attribution` has no default on purpose: unset is a question setup asks.
       9 `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
      10 true skips a host's setup without a word. The `setup` case's fixture must stay complete
      11 (`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
      12 refuses. Setup's one yes also commits what it wrote, through `setup-commit` (`cmd_setup_commit()`):
      13 one commit on the base branch in the main checkout, or proposed where `land` is `"pr"`
      14 (`closing._record_pr()`), under `_main_lock()`, of the named paths that changed and
      15 `.sdlc/setup.json` alone, staged by literal pathspec, never the tree whole, and only paths
      16 `setup_writable()` allows, never one under `work_rel()` (the register stays `inbox-commit`'s and
      17 close's). Its subject is `SETUP_SUBJECTS`' and its message nothing else, no trailer; every refusal
      18 is found before anything is staged, and a commit git refuses is unstaged again. It never pushes the
      19 base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,
      20 so it is no write before a WAIT. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

### Call 4

Command:
    cd <path-to-clone> && grep -n "unstage\|literal pathspec" scripts/sdlc.py | head; grep -n "never a problem\|nudge.*vet --strict\|vet --strict.*nudge" scripts/*.py docs/REFERENCE.md | head; grep -n "wrong true\|errs towards false" scripts/sdlc.py docs/REFERENCE.md | head
Exit: 0
Output:
    7244:            "committed anyway: unstage it first (`git restore --staged <path>`). Not stamping.",
    8151:def _unstaged(tree: Path) -> list[str]:
    8248:    stages them, and every tracked file the resolver edited beside them (`_unstaged()`, named in
    8337:        outside = _unstaged(tree)
    10230:    """Put these paths back as HEAD has them: unstaged, and their HEAD text checked out. A path
    14385:    on a refused commit unstage them again. The exit code, with `report` filled in."""
    14408:    staged; a commit git refuses is unstaged again, so either every path is committed or none.
    scripts/run_records.py:1846:    # landing reply that won't read is its own track's to say, never a problem here.
    scripts/sdlc.py:6673:    version, whose default model may differ: a nudge, never a problem. None in a host, before any
    scripts/sdlc.py:11504:# `Groups:`, naming its goal, outcomes or both. Optional, and never a problem: an uncited item is
    scripts/sdlc.py:15760:        # Warned about, never a problem: an overdue shim mustn't fail every change's gate.
    scripts/sdlc.py:16011:    # Here, not in `analyze()`: a stale base is a nudge, and `vet --strict` refuses on any problem.
    docs/REFERENCE.md:1183:unknown, never a problem and never read as `self`. `/sdlc:close` writes it as an `Sdlc-Origin:`
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history

### Call 5

Command:
    cd <path-to-clone> && grep -n "def setup_nudge" -A12 scripts/sdlc.py | grep -n "problem\|vet" ; grep -n "def cmd_setup_commit" -A14 scripts/sdlc.py | grep -i "pathspec\|literal"; grep -n "def cmd_readiness" -A10 scripts/sdlc.py | grep -i "false"
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    cd <path-to-clone> && grep -rn "never a problem" scripts/sdlc.py | grep -i "nudge\|setup" | head -5; grep -n "literal" scripts/sdlc.py | grep -i "setup\|pathspec\|stage" | head
Exit: 0
Output:
    scripts/sdlc.py:6673:    version, whose default model may differ: a nudge, never a problem. None in a host, before any
    14390:            ["git", "-C", str(home), "--literal-pathspecs", *args],
    14395:            _git(home, "--literal-pathspecs", "reset", "-q", "--", *paths)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history

### Call 7

Command:
    cat > /tmp/561-setup-para.md <<'EOF'
    **Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so a
    block the host changed is never proposed. `status`'s setup nudge (`setup_nudge()`) runs `drift` only
    when the record is older than the plugin, and shows only while `drift_pending()`, the rule
    `complete` shares, so a release that changed nothing leaves no nudge and no record to write.
    `breaking` is only what the plugin would now misread: rename or drop a config key, or make the
    script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
    same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false. The
    `setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). A nudge in
    `status` is never a problem: `vet --strict` refuses. Setup's one yes also commits what it wrote,
    through `setup-commit` (`cmd_setup_commit()`): one commit on the base branch in the main checkout,
    or proposed where `land` is `"pr"` (`closing._record_pr()`), under `_main_lock()`, of the named
    paths that changed and `.sdlc/setup.json` alone, by literal pathspec, and only paths
    `setup_writable()` allows, never one under `work_rel()`. Its subject is `SETUP_SUBJECTS`', no
    trailer; every refusal is found before anything is staged. It never pushes the base branch and is
    never in `READ_ONLY`; its `--check` writes nothing. `/sdlc:setup tune` reads `sdlc.py tune`
    (`retro.tune()`), each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and
    its yes files seeds by `inbox-commit` before the config. REFERENCE.md, *After an update*.
    EOF
    wc -l < /tmp/561-setup-para.md; awk 'length > 100 {print NR": "length}' /tmp/561-setup-para.md
Exit: 0
Output:
          19

### Call 8

Command:
    grep -n "AGENTS" -A4 .sdlc/work/561-setup-tunes-settings-from-history/checks.md .sdlc/work/561-setup-tunes-settings-from-history/spec.md | head -40
Exit: 0
Output:
    .sdlc/work/561-setup-tunes-settings-from-history/checks.md:75:grep -qF '/sdlc:setup tune' AGENTS.md
    .sdlc/work/561-setup-tunes-settings-from-history/checks.md-76-```
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md:62:R19. `docs/REFERENCE.md` (*After an update*) describes `tune`'s output and `/sdlc:setup tune`. `docs/FEATURES.md` has a `tune` entry, and `docs/PROCESS.md`'s setup node names the n
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-63-
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-64-Nits taken in: none
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-65-
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-66-## Design
    --
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md:110:**Line budgets.** `SKILL.md` is at its 150-line limit and gains three `allowed-tools` rules, so the same change trims it. The `pr-check` offer, said in both Step 0 and Step 6, is
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-111-
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-112-**Boundaries.**
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-113-
    .sdlc/work/561-setup-tunes-settings-from-history/spec.md-114-- **Always:** cites a figure with its `n`, or says unmeasured.

### Call 9

Command:
    python3 - <<'EOF'
    p='/tmp/561-setup-para.md'; s=open(p).read()
    old='''trailer; every refusal is found before anything is staged. It never pushes the base branch and is
    never in `READ_ONLY`; its `--check` writes nothing. `/sdlc:setup tune` reads `sdlc.py tune`
    (`retro.tune()`), each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and
    its yes files seeds by `inbox-commit` before the config. REFERENCE.md, *After an update*.
    '''
    new='''trailer; every refusal is found before anything is staged. It never pushes and is never in
    `READ_ONLY`; its `--check` writes nothing. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`),
    each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds
    by `inbox-commit` before the config. REFERENCE.md, *After an update*; `cmd_setup_commit()`.
    '''
    assert old in s; s=s.replace(old,new); open(p,'w').write(s)
    EOF
    wc -l < /tmp/561-setup-para.md; awk 'length > 100 {print NR": "length}' /tmp/561-setup-para.md
Exit: 0
Output:
          19

### Call 10

Command:
    python3 - <<'EOF'
    p='/tmp/561-setup-para.md'; s=open(p).read()
    s=s.replace("*After an update*; `cmd_setup_commit()`.","*After an update*; `cmd_readiness()`."); open(p,'w').write(s)
    EOF
    wc -l < /tmp/561-setup-para.md; awk 'length > 100 {print NR": "length}' /tmp/561-setup-para.md; tail -2 /tmp/561-setup-para.md
Exit: 0
Output:
          19
    each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds
    by `inbox-commit` before the config. REFERENCE.md, *After an update*; `cmd_readiness()`.

### Call 11

Command:
    python3 - <<'EOF'
    import re
    p='AGENTS.md'; s=open(p).read()
    start=s.index('**Setup: `drift()` and `readiness`.**'); end=s.index('\n\n',start)+1
    new=open('/tmp/561-setup-para.md').read()
    s=s[:start]+new+s[end:]
    open(p,'w',newline='\n').write(s)
    EOF
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; awk '/^\*\*Setup:/{f=1} f&&/^$/{print; exit} f' AGENTS.md | tail -3; grep -c "" AGENTS.md
Exit: 0
Output:
         399
    each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds
    by `inbox-commit` before the config. REFERENCE.md, *After an update*; `cmd_readiness()`.

    540

### Call 12

Command:
    python3 - <<'EOF'
    s=open('<path-to-clone>/AGENTS.md').read()
    start=s.index('**Setup: `drift()` and `readiness`.**'); end=s.index('\n\n',start)+1
    s=s[:start]+open('/tmp/561-setup-para.md').read()+s[end:]
    lines=s.splitlines(); a=lines.index("## Architecture"); sec=lines[a:lines.index("## Invariants the tests enforce")]
    blocks,b=[],[]
    for l in (*sec,""):
        if l.strip(): b.append(l)
        elif b: blocks.append(b); b=[]
    print("stacked section", len(sec), "longest block", max(map(len,blocks)), "long lines", sum(len(l)>100 for l in lines))
    EOF
Exit: 0
Output:
    stacked section 399 longest block 30 long lines 0

### Call 13

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 2.03s

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 15

Command:
    ls .sdlc/work/561-setup-tunes-settings-from-history/build/; cat .sdlc/work/561-setup-tunes-settings-from-history/build/patch-1.md 2>/dev/null; grep -n "^- \[" .sdlc/work/561-setup-tunes-settings-from-history/decisions.md | tail -5
Exit: 0
Output:
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-2.gate.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    3:- [x] R1 (person, patch): trim AGENTS.md's Architecture section so it stays within its 400 lines when stacked on main; the landing gate failed test_agents_md_architecture_stays_a_map at 404

