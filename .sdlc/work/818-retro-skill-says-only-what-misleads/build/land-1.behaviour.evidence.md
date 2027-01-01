# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e38c6dab-ebbf-4169-ba93-9b1e4d17d6f9
Task: land-review

### Call 1

Command:
    cat .sdlc/work/818-retro-skill-says-only-what-misleads/intent.md; ls .sdlc/work/818-retro-skill-says-only-what-misleads; git diff --stat 23e42899e6dc23c2517a4a91d791d7403c199ef0...HEAD; cat .sdlc/work/818-retro-skill-says-only-what-misleads/build/round-*.gate.md | head -30
Exit: 0
Stages: 0 0
Output:
     tests/test_skills.py                               |   83 +-
     37 files changed, 2109 insertions(+), 246 deletions(-)
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 1db14cddda166a30d43f9f066e135cdfdd0fe0f9
    Changed: 21fd01953ef03b0797fbdf2c9ae7b5f986645204191c1abcc0428757412d015d
    Build: 6f250c065136779c
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 368.2s, ended 2027-01-01T15:27:21Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cat .sdlc/work/818-retro-skill-says-only-what-misleads/checks.md; wc -c skills/retro/SKILL.md; git diff 23e42899e6dc23c2517a4a91d791d7403c199ef0...HEAD -- tests/test_skills.py tests/static_gate.py | grep -n 'retro' | head -20; git diff 23e42899e6dc...HEAD --stat -- scripts | tail -2
Exit: 0
Stages: 0 0
Output:
    9:+    "tests/test_skills.py::test_retro_s_skill_stays_under_its_budget",
    17:@@ -1266,7 +1266,7 @@ def test_retro_cites_the_report_and_lets_the_script_write_it() -> None:
    20:     steps = _steps("retro")
    26:@@ -1294,10 +1294,9 @@ def test_the_retro_wait_asks_the_rating_second_in_its_dialog() -> None:
    29: def test_the_retro_skill_reads_the_last_rating() -> None:
    33:     steps = _steps("retro")
    38:@@ -1352,9 +1351,9 @@ def test_retro_closes_its_own_loop_and_release_says_when_one_is_due() -> None:
    40:     names the status changes it approves. Release passes the nudge on; nothing runs a retro."""
    41:     text = frontmatter.load(ROOT / "skills" / "retro" / "SKILL.md").content
    47:     assert "Since the last retrospective" in " ".join(direction.split())
    50:@@ -1376,13 +1375,11 @@ def test_ship_records_its_findings_and_close_and_retro_name_the_numbers() -> Non
    53:     retro = frontmatter.load(ROOT / "skills" / "retro" / "SKILL.md").content
    54:-    step0 = retro.split("## Step 0")[1].split("## Step 1")[0]
    56:-    process = retro.split("3. **Process.**")[1].split("4. **Direction.**")[0]
    57:+    process = retro.split("3. **Process.**")[1].split("4. **Product**")[0]
    66: def test_nits_are_offered_early_recorded_at_ship_and_counted_by_retro() -> None:
    74:+def test_retro_s_skill_stays_under_its_budget() -> None:
    75:+    """818 (O7): every run reads the retro's `SKILL.md` whole, so Step 0 says only what a figure's
    76:+    name doesn't, and the rest of what `retro` prints is in the output and REFERENCE.md."""
    77:+    size = len(BY_ID["sdlc:retro"].read_bytes())

### Call 3

Command:
    B=23e42899e6dc23c2517a4a91d791d7403c199ef0; git diff --quiet $B -- scripts/ templates/; echo s=$?; test "$(git show $B:skills/retro/SKILL.md | sed -n '/^## Step 4/,$p')" = "$(sed -n '/^## Step 4/,$p' skills/retro/SKILL.md)"; echo t=$?; grep -n 'budget' tests/test_skills.py | grep -i retro; uv run --quiet --group dev pytest -q tests/test_skills.py -k "retro" 2>&1 | tail -3; cat .sdlc/work/818-retro-skill-says-only-what-misleads/build/round-1.behaviour.evidence.md | head -5
Exit: 0
Output:
    s=0
    (eval):1: bad substitution
    t=1
    1648:def test_retro_s_skill_stays_under_its_budget() -> None:
    ..............................................                           [100%]
    46 passed, 725 deselected in 0.44s
    # Evidence: reviews/round-1/behaviour.md

    > Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land`

    ## Run 1

### Call 4

Command:
    B=23e42899e6dc23c2517a4a91d791d7403c199ef0; git show $B:skills/retro/SKILL.md | sed -n '/^## Step 4/,$p' > /tmp/old818.txt; sed -n '/^## Step 4/,$p' skills/retro/SKILL.md > /tmp/new818.txt; cmp /tmp/old818.txt /tmp/new818.txt; echo $?; git show $B:skills/retro/SKILL.md | wc -c
Exit: 0
Stages: 1 0
Output:
    (eval):1: bad substitution
    cmp: EOF on /tmp/old818.txt
    1
    (eval):1: bad substitution
           0

### Call 5

Command:
    B=23e42899e6dc23c2517a4a91d791d7403c199ef0; git show ${B}:skills/retro/SKILL.md > /tmp/old818full.txt; wc -c < /tmp/old818full.txt; sed -n '/^## Step 4/,$p' /tmp/old818full.txt > /tmp/old818.txt; cmp /tmp/old818.txt /tmp/new818.txt; echo $?
Exit: 0
Output:
       48282
    0

