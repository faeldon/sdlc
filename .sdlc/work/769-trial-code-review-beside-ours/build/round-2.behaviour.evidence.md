# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8675b478-eaf5-4b5f-8827-ab67bf18669b
Task: review

### Call 1

Command:
    cat .sdlc/work/769-trial-code-review-beside-ours/build/round-2.gate.md | head -30; grep -n "def records" -A60 plugins/factory/scripts/trial.py | head -120
Exit: 0
Stages: 0 0
Output:
    516-
    517-        stage = _stage_of(show("intent.md"))
    518-        if (change := _change_record(name, "open", None, show, stage)) is not None:
    519-            found[name] = change
    520-    return {"changes": list(found.values()), "fixed": fixed}
    521-
    522-
    523-def _ever_recorded(main: Path, base: str, work: str) -> set[str]:
    524-    """The changes whose folder ever held a trial record in the base branch's history, a dropped
    525-    change's branch included through its `Drop` merge: one `git log` of the commits that added
    526-    one, so `records()` shows only those."""
    527-    rel = factory.run_records.TRIAL_RECORD.as_posix()
    528-    log = factory._git(
    529-        main, "log", "--full-history", "--diff-filter=A", "--name-only", "--format=", base, "--",
    530-        f"{work}/*/{rel}",
    531-    ) or ""  # fmt: skip
    532-    names = set()
    533-    for line in log.splitlines():
    534-        name, _, rest = line.strip().removeprefix(f"{work}/").partition("/")
    535-        if rest == rel:

### Call 2

Command:
    sed -n 535,545p plugins/factory/scripts/trial.py; time python3 -I - <<'E'
    import importlib.util,sys
    sys.path.insert(0,'plugins/factory/scripts')
    E
    git log --full-history --diff-filter=A --name-only --format= main -- '.sdlc/work/*/runs/trial.md' | head; grep -n "_ever_recorded\|full_history\|never_shows\|held" tests/test_trial.py | head -20
Exit: 0
Stages: 0 0
Output:
            if rest == rel:
                names.add(name)
        return names


    def _drops(main: Path, base: str) -> dict[str, str]:
        """Each `Drop <name>` record on the base branch's first-parent line, by name: the branch
        commit it merged, which holds the dropped change's folder."""
        log = factory._git(main, "log", "--first-parent", "--format=%P%x00%s", base) or ""
        out = {}
        for line in log.splitlines():
    python3 -I - <<<''  0.01s user 0.00s system 90% cpu 0.010 total
    949:def test_the_count_shows_only_the_changes_that_ever_held_a_record(tmp_path, monkeypatch) -> None:
    951:    held a trial record, and only those are shown, never each landed change and drop."""

### Call 3

Command:
    SDLC_CPUS=2 timeout 600 uv run --group dev pytest tests/test_trial.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......................                                                  [100%]
    23 passed in 7.96s

### Call 4

Command:
    sed -n 940,1010p tests/test_trial.py; cat .sdlc/work/769-*/checks.md | head -40
Exit: 0
Stages: 0 0
Output:
    grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\(' | grep -qF 'def cmd_trial('
    grep -nE '(^|[^`._a-zA-Z])result\(' plugins/factory/scripts/trial.py | grep -v 'def result(' | grep -c . | grep -qx 0
    ```

    ## The trial is on here

    R20: this repo's `.sdlc/factory.toml` sets `[trial] code-review = true`, its comment says how the
    trial ends and that the person decides, and the header names `[trial]`; only a revert of the
    setting could fail it.

    ```sh
    grep -A6 -x '\[trial\]' .sdlc/factory.toml | grep -qx 'code-review = true'
    grep -qzE 'after[[:space:]]+30[[:space:]]+counted[[:space:]]+changes[[:space:]]+or' .sdlc/factory.toml
    grep -qzE 'The[[:space:]]+person[[:space:]]+decides[[:space:]]+what[[:space:]]+stays' .sdlc/factory.toml
    grep -qzE 'and[[:space:]]+\[trial\][[:space:]]+differ[[:space:]]+from[[:space:]]+the[[:space:]]+defaults' .sdlc/factory.toml
    ```

    ## The trial's docs

    R21: the factory README's bullet, commented key and *Mechanism* paragraph, CONTRIBUTING.md's

