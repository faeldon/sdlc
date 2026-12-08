# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 49bd012f-3b16-4bba-9e6a-e5509ba9e83e
Task: decided

### Call 1

Command:
    cat .sdlc/work/323-checks-rerun-docs/decisions.md; ls .sdlc/work/323-checks-rerun-docs/reviews/round-1/; cat .sdlc/work/323-checks-rerun-docs/reviews/round-1/verified.md 2>/dev/null
Exit: 1
Output:
    # Decisions

    - [x] D1 (behaviour round 1, blocking): Should the new rerun sentences in `guide/process.md` and `docs/FEATURES.md` say when the factory landing actually reruns the checks? Both say it reruns them "before its commit and again as stacked", a
      - OPTION: qualify both, for example "reruns it through `factory.py accept` before its commit unless it already passed on the build as it stands, and again on a change the train moves" — matches the code and still passes the guide and feat
      - OPTION: keep the intent's wording — short, and the same shape as the landing's question; a host reads that a rerun happens before the commit when a passed precheck means none does
      - WHY: the intent's purpose is that readers learn what the code does
    behaviour.md
    code.md
    docs.md

### Call 2

Command:
    cat .sdlc/work/323-checks-rerun-docs/reviews/round-1/*.md
Exit: 0
Output:
    - CHANGE: [context] guide/process.md:292: the new text says that for a factory change "the landing reruns it through `factory.py accept`, before its commit and again as stacked". The run before the commit happens only for checks the build's
    - CHANGE: [context] docs/FEATURES.md:166: the `checks.md` entry says "the factory landing reruns through `factory.py accept`, before its commit and again as stacked", with the same omission. Edit to: "and the factory landing reruns through
    - PREEXISTING: [context] templates/checks.md:4: the note says the landing reruns every check before it commits, including through `factory.py accept` for a factory change. A factory landing doesn't rerun, before the commit, a check that `pr
    - PREEXISTING: [context] plugins/factory/skills/land/SKILL.md:146: the "fullest form" of the question says "its undone notes carried or dropped". When a batch has a proposed bug, `land_question()` says "its undone notes carried, filed as bu

    ## Notes

    - NIT: plugins/factory/scripts/factory.py:5671: the new sentence about `_run_setup()` and `shots()` now comes just before "Its environment is `child_env(jobs)`", so "Its" can read as referring to `shots()`. "A check's environment is" would

    **Done well**
    - The `_run_check()` docstring now matches `landing.py`'s header word for word on who runs a host's command. It also agrees with `AGENTS.md:332` and `plugins/factory/README.md:961`.
    - The two clauses added to the land skill's question, "slow gate" and the approval of failed or skipped cases, match `land_question()` in wording and order.
    - The guide edit stays in `guide/`, and `.sdlc/setup.json` was recorded again.

    **Read**
    - The change's `intent.md`, `plan.md`, `checks.md`, `build/round-1.md`, the start of `build/round-1.gate.md`, and the diff. The folder has no `spec.md` or `decisions.md`.
    - `AGENTS.md`, plus targeted searches and excerpts of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `docs/FEATURES.md` and `plugins/factory/README.md`. I did not read these end to end, apart from `AGENTS.md`.
    - `land_question()` and the related parts of `landing.py`, and the land skill's Steps 2 and 3.
    - I ran only `git status`, `git diff`, `grep`, `sed`, `cat` and `ls`.

### Call 3

Command:
    sed -n 160,170p plugins/factory/README.md; sed -n 1008,1016p docs/REFERENCE.md; grep -n "as stacked" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py | head -20; sed -n 1715,1745p plugins/factory/scripts/landing.py
Exit: 0
Output:
        # on it as it stands before the rerun commits, as at `stage: test` (316).
        uncommitted = at_test or factory._commit_failed(root, folder)
        checks = (pre.get("checks") or {}).get("checks")
        if uncommitted and checks and _accept_state(root, folder) != "PASS":
            out["before"].append("accept")
        if at_test and _cases_due(pre) and not _note_says(folder, factory.CASES_RE):
            out["before"].append("cases")
        return out


    def cmd_land(root: Path, ident: str, by: str) -> int:
        """Land change `ident`'s first half, in its worktree: the impact on `intent.md` (the one the
        person gave at `train --begin`, else the approver's, 275 R4),
        `sdlc.py ship` (stamped, the change's own paths staged; the seed is retired at close) and the
        commit with `land_message()`; `filed_nits`, the `[nit]` entries the person's yes filed
        (`_dispose()`). It stops there, `state: committed`, the commit the train's pre-train commit:
        bringing the change up to date is the train's (`cmd_train()`, `resolve --onto`), never a
        rebase here. A change landed before, its commit made, is `committed` again with nothing
        written. Or `refused`, with why."""
        folder, refusal = factory.find_change(root, ident)

### Call 4

Command:
    sed -n 183,195p plugins/factory/skills/land/SKILL.md; sed -n 2970,3000p plugins/factory/scripts/landing.py
Exit: 0
Output:
                continue
            verdict = land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                continue
            if verdict["next"] == "stop":
                return ejecting(name, "; ".join(verdict["problems"]), "review")
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
        stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left

### Call 5

Command:
    grep -n "def land_round" -A15 plugins/factory/scripts/factory.py; grep -n "def land_verdict" -A25 plugins/factory/scripts/landing.py | grep -n "accept" 
Exit: 0
Output:
    8767:def land_round(folder: Path) -> int:
    8768-    """The landing review round under way: `reviews/land-<n>/`, the highest, 0 before any."""
    8769-    found = [p.name[5:] for p in (folder / "reviews").glob("land-*") if p.is_dir()]
    8770-    return max((int(n) for n in found if n.isdigit()), default=0)
    8771-
    8772-
    8773-LAND_MOVES = Path("runs") / "land-moves"
    8774-
    8775-
    8776-def _record_move(root: Path, folder: Path, cfg: dict) -> str | None:
    8777-    """One more move of the base branch, the tip it saw, a line of `runs/land-moves`; or why not:
    8778-    the base branch's `[land] moves` already followed."""
    8779-    path = folder / LAND_MOVES
    8780-    seen = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    8781-    base = _base(root) or "the base branch"
    8782-    if len(seen) >= cfg["land"]["moves"]:

### Call 6

Command:
    grep -n '"land-\|land-{' plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head; grep -n "def land_verdict" plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:77:    "land-fix --commit"
    plugins/factory/scripts/landing.py:194:    return {factory.RENAMED.get(r, r) for r, _, rnd in pairs if rnd.strip() == f"land-{n}"}
    plugins/factory/scripts/landing.py:202:    want = [f"land-{n}", factory.REASK]
    plugins/factory/scripts/landing.py:319:    marker = folder / "runs" / "land-resolved"
    plugins/factory/scripts/landing.py:718:            lines += listed(f"Kept by the landing review (land-{kept['round']})", kept["lines"])
    plugins/factory/scripts/landing.py:903:        said = f"the landing review kept {len(kept['lines'])} change(s) in land-{kept['round']}"
    plugins/factory/scripts/landing.py:906:            excluded.append(f"{said} after a fix asked for those of land-{j}: ship it by hand")
    plugins/factory/scripts/landing.py:1586:        (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/landing.py:2297:    answered = n and (d := folder / "reviews" / f"land-{n}").is_dir() and any(d.iterdir())
    plugins/factory/scripts/landing.py:2303:    (folder / "reviews" / f"land-{k}").mkdir(parents=True, exist_ok=True)
    4109:def land_verdict(root: Path, folder: Path, cfg: dict, n: int, settled: bool = False) -> dict:

### Call 7

Command:
    sed -n 1570,1590p plugins/factory/scripts/landing.py; sed -n 2285,2305p plugins/factory/scripts/landing.py
Exit: 0
Output:
        words = read_fix_words(folder, ask or "")
        if words is None:
            why = f"{ask} isn't a `- [x] {ask} (person, fix): …` line in decisions.md"
            return factory.emit({**out, "refusals": [why]}, 1)
        entries = _status_entries(root)
        if entries is None:
            return factory.emit({**out, "refusals": ["git status couldn't be read"]}, 1)
        cfg, _ = factory.load_config(root)
        # A round a stack opened, which no reviewer has answered yet, takes the fix itself, so its
        # review reads it at the run's depth (154); one answered takes it only once it has passed.
        # A round counted, its folder gone by now, is one no reviewer has answered (nit -80).
        answered = n and (d := folder / "reviews" / f"land-{n}").is_dir() and any(d.iterdir())
        untouched = n and factory.land_ask(folder, n) is None and not answered
        if n and not untouched and land_verdict(root, folder, cfg, n)["next"] != "pass":
            why = f"landing round {n} hasn't passed: a fix is asked only after it does"
            return factory.emit({**out, "refusals": [why]}, 1)
        k = n if untouched else n + 1
        (folder / "reviews" / f"land-{k}").mkdir(parents=True, exist_ok=True)
        path = factory.land_ask_path(folder, k)
        path.parent.mkdir(parents=True, exist_ok=True)

### Call 8

Command:
    sed -n 5665,5673p plugins/factory/scripts/factory.py | awk '{print length": "$0}'; grep -n "line-length" pyproject.toml
Exit: 0
Output:
    99:     """Run the base branch's `[commands] check` in `root`, within `GATE_TIMEOUT`, with the share of
    90:     `jobs` in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    91:     (`capture`, its output into the record) and `check` (its output straight through to the
    93:     caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    96:     train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    95:     commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and
    99:     `[ui] shoot`. A check's environment is `child_env(jobs)`, with `extra` over it: a round check's
    79:     `ROUND_ENV`, given by `gate` alone. Raises what `subprocess.run` raises."""
    15:     if capture:
    27:line-length = 100

### Call 9

Command:
    sed -n 20,50p .sdlc/work/323-checks-rerun-docs/checks.md
Exit: 0
Output:
    ```sh
    grep -F -- '- **`checks.md`**' docs/FEATURES.md | grep -qF 'factory.py accept'
    ```

    ## The process guide says the factory landing reruns the checks

    Only a revert of the guide's Acceptance bullet could drop it.

    ```sh
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`'
    ```

    ## The land skill's fullest question reads as land_question() words it

    Only a revert of the skill's copy could bring back "its build check" or drop the cases' clause.

    ```sh
    grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md
    ```

### Call 10

Command:
    python3 - <<'EOF'
    p='.sdlc/work/323-checks-rerun-docs/checks.md'
    s=open(p).read()
    s=s.replace("""## The feature map's checks.md entry names the factory landing's accept

    Only a revert of the entry could drop `factory.py accept` from it.

    ```sh
    grep -F -- '- **`checks.md`**' docs/FEATURES.md | grep -qF 'factory.py accept'
    ```""","""## The feature map's checks.md entry names the factory landing's accept, and when it runs

    Only a revert of the entry could drop `factory.py accept` from it, or the precheck and the move
    that decide when it runs.

    ```sh
    grep -F -- '- **`checks.md`**' docs/FEATURES.md | grep -F 'factory.py accept' | grep -F 'unless the build' | grep -qF 'once the train moves the change'
    ```""")
    s=s.replace("""## The process guide says the factory landing reruns the checks

    Only a revert of the guide's Acceptance bullet could drop it.

    ```sh
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`'
    ```""","""## The process guide says when the factory landing reruns the checks

    Only a revert of the guide's Acceptance bullet could drop it.

    ```sh
    tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`, before its commit unless the build'"'"'s `precheck` already passed it on the change as it stands, and again once the train moves the change'
    ```""")
    s=s.replace("""Only a revert of the skill's copy could bring back "its build check" or drop the cases' clause.

    ```sh
    grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md""","""Only a revert of the skill's copy could bring back "its build check" or drop the cases' or the
    bugs' clause.

    ```sh
    grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && grep -qF 'its undone notes carried, filed as bugs or dropped' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md""")
    open(p,'w').write(s)
    EOF
    grep -c "once the train moves\|filed as bugs" .sdlc/work/323-checks-rerun-docs/checks.md
Exit: 0
Output:
    3

### Call 11

Command:
    cat templates/notes.md
Exit: 0
Output:
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py record
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.13.0, 3 doc(s))

### Call 13

Command:
    uv run --quiet --script scripts/sdlc.py accept 323
Exit: 0
Output:
          "command": "tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`, before its commit unless the build'\"'\"'s `precheck` already passed it on the change as it stands, and again once the train moves
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The land skill's fullest question reads as land_question() words it",
          "command": "grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && grep -qF 'its undone notes carried, filed as bugs or dropped' plugins/factory/skills/land/SKI
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 14

Command:
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_defaults.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 44%]
    ........................................................................ [ 55%]
    ........................................................................ [ 66%]
    ........................................................................ [ 77%]
    ........................................................................ [ 88%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    654 passed in 4.38s

### Call 15

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

