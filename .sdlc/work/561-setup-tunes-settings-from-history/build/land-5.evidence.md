# Evidence: build/land-5.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0c14088b-5254-43b9-88a7-4bea8035499f
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md; git show 1158e39f71b36cd16eabad72086974a6b27c6531 -- AGENTS.md
Exit: 0
Output:
    257:<<<<<<< HEAD
    270:=======
    295:>>>>>>> 431ba566 (Setup tunes a host's sdlc settings from what its history shows)

### Call 2

Command:
    git show 2c27824fe337d518c89f2539d2da453dc2983b47 -- AGENTS.md
Exit: 0
Output:
    -setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.
    +`status` writes and the board only reads), and ship's marker of the step a ship by hand is at,
    +`sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`, written by `base`, `resolve`, `preflight`, `accept` and
    +`findings` only with `--shipping`, removed by `ship`, read by `shipping_of()` for the board and
    +`status`, and holding ship's review rounds, which `findings --shipping` records and `preflight
    +--fixes` and the question read, `review_rounds_of()`), are the four writes made with no WAIT outside
    +the ten above, since each is state like the main lock, not an artifact, and dirties no checkout; on
    +a deep diff a round also keeps each path's content as an unreferenced blob (`hash-object -w`), which
    +`git gc` prunes. The factory makes one more write of that kind: `land-check --asking`, run once in
    +the land skill's Step 2, records what that question shows in the git common dir (`LAND_SHOWN`,
    +`write_shown()`, 510), so the next question leads with what changed; it is refused in an agent's
    +session and under autopilot. `status` reads only the update cache (`update_nudge()`), and reaches
    +the tracker for CI at most once in `CI_EVERY` per tip, and for pull requests once in `PR_EVERY`; a
    +copy read in place (`in_place()`, its root has `.git`) is never checked or told. `update` writes and
    +reaches the network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the
    +script lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`;
    +`/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an update*.

     **Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
     names, so no hook stands between a model and a skill's step; the script checks what a step

### Call 3

Command:
    sed -n 255,271p AGENTS.md
Exit: 0
Output:
    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    <<<<<<< HEAD
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, at a session's
    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Its cache (`UPDATE_CACHE`), the base branch's CI reading
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's reading
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in
    `READ_ONLY`. REFERENCE.md, *After an update*.
    =======
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs

### Call 4

Command:
    python3 - <<'E'
    p='AGENTS.md'
    L=open(p).read().split('\n')
    # indices: 256 '<<<<<<<' is line 257 -> idx 256; ======= idx 269; >>>>>>> idx 294
    assert L[256].startswith('<<<<<<<') and L[269]=='=======' and L[294].startswith('>>>>>>>')
    head=L[257:269]
    head[-2:]=["`update` writes and reaches the network, so it is not in `READ_ONLY`. `/sdlc:setup tune` reads","`sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an update*."][0:2] if False else head[-2:]
    head[-1]="`READ_ONLY`. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an\nupdate*."
    L[256:295]=head
    open(p,'w',newline='\n').write('\n'.join(L))
    E
    sed -n 255,272p AGENTS.md; grep -c '^<<<<<<<\|^>>>>>>>' AGENTS.md; awk 'length>100' AGENTS.md|wc -l
    uv run --group dev pytest -q tests/test_feature_map.py -k agents_md 2>&1|tail -3
Exit: 0
Output:
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, at a session's
    `startup`, which only advises, never updates, and reaches the network at most once a day
    (`scripts/updates.py`'s docstring). Its cache (`UPDATE_CACHE`), the base branch's CI reading
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), and the issues register's reading
    (`REGISTER_CACHE`, 558) are the five writes made with no WAIT outside the ten above, since each is
    state like the main lock, not an artifact, and dirties no checkout; on a deep diff a round also
    keeps each path's content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The
    factory makes one more, `land-check --asking`'s record of what the landing question shows
    (`LAND_SHOWN`, `landing.write_shown()`). `update` writes and reaches the network, so it is not in
    `READ_ONLY`. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an
    update*.

    **Output checks: `artifact_gaps()`.** A plain request is the person's consent to the step it
    names, so no hook stands between a model and a skill's step; the script checks what a step
    0
           1
    ..                                                                       [100%]
    2 passed, 13 deselected in 0.25s

### Call 5

Command:
    awk 'length>100{print NR": "length}' AGENTS.md; git diff --stat -- AGENTS.md | tail -1
Exit: 0
Output:
    12: 103
     1 file changed, 2 insertions(+), 1 deletion(-)

