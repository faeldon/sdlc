# Evidence: build/land-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a1c2837c-1346-460e-926c-da09576ecc32
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md skills/setup/SKILL.md tests/test_retro.py
Exit: 0
Output:
    AGENTS.md:314:<<<<<<< HEAD
    AGENTS.md:327:=======
    AGENTS.md:339:>>>>>>> 16d207aa (Setup tunes a host's sdlc settings from what its history shows)

### Call 2

Command:
    git diff --name-only --diff-filter=U; git diff -- skills/setup/SKILL.md tests/test_retro.py | head -20; git log -3 --format=%h\ %s HEAD
Exit: 0
Output:
    +++ b/skills/setup/SKILL.md
    @@@ -1,7 -1,7 +1,7 @@@
      ---
      name: setup
    - description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one person or a team, tracked
    - argument-hint: "[product | project — add that doc | reset <doc | template | all>]"
     -description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one person or a team, tracked
    ++description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one person or a team, tracked
    + argument-hint: "[product | project — add that doc | tune — fit the settings to the history | reset <doc | template | all>]"
      allowed-tools:
        - AskUserQuestion
        - Read
    @@@ -24,11 -27,10 +27,10 @@@ disable-model-invocation: tru

      # Setup — make a repo ready for the change pipeline

    - Runs once per repo, and again whenever someone wants to know whether it is still set up, which is
    f53783c5 File 2026-12-25-18
    8d11c8b1 File 2026-12-25-17
    1a26bf2f File 2026-12-25-16

### Call 3

Command:
    grep -c '<<<<<<<\|>>>>>>>' skills/setup/SKILL.md tests/test_retro.py; git diff skills/setup/SKILL.md | grep -n '^++\|^ +\|^+ ' | cut -c1-150 | head -60
Exit: 0
Output:
    78:+ an option in that order, labelled as written, `header` the skill's name, and each path with its
    79:+ edit's diff, and each seed exactly as it will be appended, as the `preview` of each yes option. A
    80:+ preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k>
    81:+ more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes
    82:+ typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable
    83:+ or refused, ask the same text, answers in parentheses, right after what the preview holds, and stop.
    87:++**Write nothing until the human says yes.** "Change one" redrafts that one, "leave one out" drops it
    88:++from the list, and either asks again. Approval is for this list only.
    96:+ With seeds, do `tune.md`'s *After the yes* first: they are committed before the config is written.
    100:++Write each file, `Edit` each existing one exactly as approved: a `refresh` doc as its approved
    101:++`proposed` text, a `factory` entry's `proposed` being `.sdlc/factory.toml`'s new text, its key's one
    102:++line gone. The script deletes a template override being reset, by its file name in
    103:+ `.sdlc/templates/`, and refuses one with uncommitted edits:
    112:++this run created, none on a refresh; `--gitignore-line` when it added the `.claude/worktrees/` line). Then commit what was
    127:+ reset, what was taken and what was left in `report` and why. With `archive.target` `github`, offer
    133:++`sdlc.py pr-check` (what `[git] land = "pr"` needs), run only if the human asks. End with each
    134:++commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for the
    135:++human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
    136:++below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:
    145: +- Pushing the base branch, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.

### Call 4

Command:
    python3 - <<'E'
    p='AGENTS.md'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n'); m=s.index('=======\n',a); e=s.index('>>>>>>> 16d207aa'); e2=s.index('\n',e)+1
    head=s[a+13:m]
    old="base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,\nso it is no write before a WAIT. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.\n"
    assert old in head
    new="base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,\nso it is no write before a WAIT. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`), each key's\nfigures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds by\n`inbox-commit` before the config. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.\n"
    open(p,'w',newline='\n').write(s[:a]+head.replace(old,new)+s[e2:])
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md; sed -n 312,330p AGENTS.md; grep -n "def test.*tune" tests/test_retro.py | head; grep -c "ARCH_LOOKBACK\|def tune" scripts/retro.py
Exit: 0
Output:
    script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
    same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    true skips a host's setup without a word. The `setup` case's fixture must stay complete
    (`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
    refuses. Setup's one yes also commits what it wrote, through `setup-commit` (`cmd_setup_commit()`):
    one commit on the base branch in the main checkout, or proposed where `land` is `"pr"`
    (`closing._record_pr()`), under `_main_lock()`, of the named paths that changed and
    `.sdlc/setup.json` alone, staged by literal pathspec, never the tree whole, and only paths
    `setup_writable()` allows, never one under `work_rel()` (the register stays `inbox-commit`'s and
    close's). Its subject is `SETUP_SUBJECTS`' and its message nothing else, no trailer; every refusal
    is found before anything is staged, and a commit git refuses is unstaged again. It never pushes the
    base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,
    so it is no write before a WAIT. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`), each key's
    figures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds by
    `inbox-commit` before the config. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs
    7

### Call 5

Command:
    grep -n "tune" tests/test_retro.py | head; git diff tests/test_retro.py | head -40; uv run --quiet --group dev pytest -q -n 2 tests/test_retro.py tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    794:    assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "tune.md"}
    diff --cc tests/test_retro.py
    index 6a4532bb,ef173f8f..00000000
    --- a/tests/test_retro.py
    +++ b/tests/test_retro.py
    @@@ -791,7 -790,7 +791,7 @@@ def test_prose_counts_each_of_the_plugi
          setup = prose["skills"]["setup"]
          skill = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
          assert setup["lines"] == len(skill.splitlines())
    -     assert set(setup["branches"]) == {"drafts.md", "pull-request.md"}
     -    assert set(setup["branches"]) == {"drafts.md", "tune.md"}
    ++    assert set(setup["branches"]) == {"drafts.md", "pull-request.md", "tune.md"}
          assert prose["sdlc_py_lines"] > 1000


    ........................................................................ [ 80%]
    ........................................................................ [ 87%]
    ........................................................................ [ 94%]
    ................................................................         [100%]
    1072 passed in 93.07s (0:01:33)

