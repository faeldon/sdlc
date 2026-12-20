# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d58b5941-0c48-4de6-bd02-64beb54addc9
Task: review

### Call 1

Command:
    cd .sdlc/work/503-remove-older-deploy-shim && ls -R . | head -30 && cat intent.md && cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD | tail -15
Exit: 0
Output:
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The shim is gone

    R1, R2: only putting the shim, its test or its registry entry back could fail it.

    ```sh
    ! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .
    ```

    ## REFERENCE.md says what an old entry does

    R8: only restoring the old sentence, or removing the new one, could fail it.

    ```sh
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry in any other state, which only an earlier plugin wrote, is read as it was written" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry an earlier plugin wrote re
    ```
    10e8e2eb Close 495-one-record-reader
    8d152d13 One reader of a factory run's records, loaded by both scripts, in place of pinned copies
    eae79e9b Update 2026-12-20-30

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/503-remove-older-deploy-shim && git status --short | head; cat .sdlc/work/503-remove-older-deploy-shim/build/round-1.gate.md | head -20; grep -n "R[0-9]*\." .sdlc/work/503-remove-older-deploy-shim/spec.md | head -20
Exit: 0
Output:
    Changed: 1d70d75e99fbbbe4019ff1c5005cb736b0c29af421a19ac65438718b5faba38a
    Build: c6afb222885384c6
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 249.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
    18:R1. `older_deploy()` is gone from `scripts/sdlc.py`, and `deploy_record()` returns each entry as it is written in `sdlc-deploy.json`. The comment above `DEPLOY_RECORD` and `deploy_record()`'s docstring no longer name `older_deploy()`. In
    20:R2. `tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped` is removed. `.sdlc/deprecations.toml` still exists with its header comment and example, and holds no `[[shim]]` table. Check: `checks.md` section
    22:R3. An entry in a state the plugin doesn't write is read as written and shown without error. The test entries are a `pending` entry and an `owed` entry that carry `deploy_command` and `steps`, in the shape an earlier plugin wrote. For ea
    24:R4. `status` and the board carry such an entry under Needs you without error. `status --json`'s `deploys` holds it as `deploys_of()` gives it. `status`'s text prints its `said` line under *Needs you* and counts it there, never under *Lan
    26:R5. A rerun of close never runs a deploy whose own entry is in a state it doesn't write. With the change's entry set to an old `pending`, the rerun reports `{"command": …, "ran": false, "why": "its record holds no deploy to run"}`, runs
    28:R6. Another change's entry in a state close doesn't write refuses the close, in `--check` and in the close, with `deploy_line()`'s line and `; no other change closes until then`, before anything is written. Check: `tests/test_deploy.py::
    30:R7. `sdlc.py deployed <NNN>` removes an entry in a state it doesn't write, as it does either state. Check: `tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none`, extended with one old `pending` entry that `cmd_deployed
    32:R8. docs/REFERENCE.md no longer says "An entry an earlier plugin wrote reads as one of the two states, an unfinished one as already started." In the same paragraph it says instead: "An entry in any other state, which only an earlier plug

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/503-remove-older-deploy-shim && grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "An entry in any other state, which only an earlier plugin wrote, is read as it was written"; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "reads as one of the two states"
Exit: 0
Output:
    An entry in any other state, which only an earlier plugin wrote, is read as it was written
    0

### Call 4

Command:
    uv run --group dev pytest -q -n 2 tests/test_deploy.py tests/test_deprecations.py tests/test_status.py::test_a_running_deploy_is_landing_not_needs_you tests/test_board.py::test_the_state_and_page_carry_each_open_deploy 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...

    ........................................................................ [ 90%]
    ........                                                                 [100%]
    80 passed in 12.84s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py release --check 2>&1 | head -15
Exit: 0
Output:
    {
      "version": "2.0.0",
      "next": null,
      "tag": null,
      "files": [
        ".claude-plugin/plugin.json",
        "plugins/factory/.claude-plugin/plugin.json",
        "pyproject.toml"
      ],
      "changes": [
        {
          "id": "480",
          "slug": "patched-change-lands-in-one-step",
          "name": "480-patched-change-lands-in-one-step",
          "title": "A change with a done patch round lands in one commit step",

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py release --check 2>&1 | grep -iE "shim|refus|older" | head
Exit: 0
Output:
          "problem": "A seed is often designed in a long talk between the person and the supervisor before any agent runs: the decisions and why, the options turned down and why, examples such as a rendered output, and the person's exact words
          "problem": "The evidence check's \"never ran\" refusal (`CITED_NEVER_RAN`, `plugins/factory/scripts/evidence.py`) is still the commonest spurious stop: the retrospective of 2026-12-20 counted 47 of the window's 78 spurious stops, acro
          "title": "Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record",
          "problem": "Left undone by 490-never-ran-stops-split-and-cut, carried forward when it landed: the evidence judge, `evidence_problems()` in `plugins/factory/scripts/evidence.py`, reads a reply's citations through `factory._placeholders
          "problem": "`scripts/factory_records.py` holds core's copies of how `factory.py` parses the files a run leaves in a change's folder: its decision, ledger, rounds, gate records, park, hold, steps and landing records. Each record `facto
      "refusals": [
        "shim older-deploy-record is due by 3.0.0: remove it first (scripts/sdlc.py older_deploy; its test: tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped)"

### Call 7

Command:
    git diff .sdlc/deprecations.toml | head -30; grep -n "deprecations" scripts/sdlc.py | head
Exit: 0
Output:
    @@ -9,9 +9,3 @@
     # remove_in = "2.0.0"                     # quoted X.Y.Z: the release that no longer carries it
     # where = "scripts/sdlc.py load_config"   # where the shim is
     # test = "tests/test_sdlc.py::test_old_flag_still_reads"   # optional: the test that goes with it
    -
    -[[shim]]
    -name = "older-deploy-record"
    -remove_in = "2.1.0"
    -where = "scripts/sdlc.py older_deploy"
    -test = "tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped"
    330:        "deprecations": ".sdlc/deprecations.toml",
    8569:# What one `[[shim]]` in `release.deprecations` holds: the first three always, `test` when a
    8577:def deprecations(home: Path, cfg: dict) -> dict:
    8581:    rel = cfg["release"]["deprecations"]
    8861:    """Fill a unit's `bump`, `next`, `nothing`, `due` and `deprecations` from its changes and its
    8870:    out["deprecations"] = {"overdue": overdue, "due": due, "unversioned": unversioned}
    8920:    reg = deprecations(home, cfg)
    8978:    out["deprecations"] = {
    8979:        kind: [s for e in entries for s in e["deprecations"][kind]] for kind in SHIM_STATES
    9199:    shims = deprecations(home, cfg)["shims"]

### Call 8

Command:
    sed -n 8577,8600p scripts/sdlc.py; sed -n 9190,9200p scripts/sdlc.py
Exit: 0
Output:
        entries = data.get("shim", [])
        units = [u["name"] for u in named_units(cfg)]
        if set(data) - {"shim"} or not isinstance(entries, list):
            out["problems"].append(f"{rel} may hold only [[shim]] tables")
            return out
        seen: set[str] = set()
        for n, entry in enumerate(entries, 1):
            if not isinstance(entry, dict):
                out["problems"].append(f"{rel}: shim {n} isn't a table")
    def _pick_units(
        home: Path, cfg: dict, u: dict, unit: str | None, version: str | None, github: bool
    ) -> tuple[list[dict], list[str], list[str]]:
        """The units a release with units makes, its refusals, each prefixed with its unit's name,
        and the units it leaves out and why (`held`): the one `--unit` names, else every unit with
        something to release. A unit held by its own problem is said, never a refusal of the others
        (R5); only when no unit is left is the release refused."""
        entries = {e["name"]: e for e in u["units"]}
        units = {x["name"]: x for x in named_units(cfg)}
        shims = deprecations(home, cfg)["shims"]
        refusals = list(u["problems"])

## Run 2

Session: c7c063ab-dd47-40e4-98f5-f37da2418ba0
Task: mend
Replaced: ce36c7c2b81571bc

### Call 1

Command:
    ls .sdlc/work/503-remove-older-deploy-shim .sdlc/work/503-remove-older-deploy-shim/build; cat .sdlc/work/503-remove-older-deploy-shim/intent.md; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
      old-format entry is the one consumer whose view changes. It waits on no open change.
    - **Contracts:** the deploy is run once, never retried (AGENTS.md, *Closing*); a shim lives until
      its `remove_in` (AGENTS.md, *Releasing*).

    ## Constraints

    - A deploy is never run twice: an entry that isn't `deploying` with no `started` never runs, an
      old one included.
    - An old entry must still block other closes, so `_open_deploys()` still refuses on any entry
      whatever its state.
    - `status` and the board must not crash on an entry whose state they don't know.

    ## Open questions

    - ~~Should `status` and the board say anything about an entry in a state they don't know (`pending`,
      `owed`, `failed`), such as "written by an earlier plugin: `sdlc.py deployed NNN` clears it", or
      show it as written?~~ Resolved: shown as written, by the generic stopped line that already ends
      `sdlc.py deployed NNN` (spec R3, R4); a special line would be a new shim.
    - Should the release notes tell a host to finish or clear an owed deploy (`sdlc.py deployed NNN`)
      before updating?

### Call 2

Command:
    grep -rn "older_deploy" scripts tests docs AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    grep -nE 'older-deploy-record' .sdlc/deprecations.toml
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    grep -n "test_a_deploy_record_from_before" tests/test_deploy.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    grep -nE 'older-deploy-record' .sdlc/deprecations.toml
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -n "test_a_deploy_record_from_before" tests/test_deploy.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "An entry in any other state, which only an earlier plugin wrote, is read as it was written"
Exit: 0
Output:
    An entry in any other state, which only an earlier plugin wrote, is read as it was written

### Call 8

Command:
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF "reads as one of the two states"
Exit: 0
Output:
    0

### Call 9

Command:
    grep -rn "older_deploy" scripts tests docs AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    head -30 .sdlc/work/503-remove-older-deploy-shim/build/round-1.gate.md; cat .sdlc/work/503-remove-older-deploy-shim/checks.md
Exit: 0
Output:
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The shim is gone

    R1, R2: only putting the shim, its test or its registry entry back could fail it.

    ```sh
    ! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .
    ```

    ## REFERENCE.md says what an old entry does

    R8: only restoring the old sentence, or removing the new one, could fail it.

    ```sh
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry in any other state, which only an earlier plugin wrote, is read as it was written" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "An entry an earlier plugin wrote re
    ```

