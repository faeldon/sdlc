# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ce0e8a2e-a5e9-4f59-bccc-3bf297b2cd4b
Task: build

### Call 1

Command:
    ls .sdlc/work/714-pr-landings-run-the-suite-once/ && cat .sdlc/work/714-pr-landings-run-the-suite-once/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Keep the mirror's landing run and skip only CI on `main`, or the reverse.** The person decided the suite runs once, on the pull request, and the mirror's run is the one that costs.

    ## Verification

    Unattended:
    - `./check.sh` passes, including `tests/test_ci.py` (R1, R3–R8) and `tests/test_base_ci.py` (R9).
    - `uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py` shows the new tests passing.
    - `uv run --group dev pytest -q -m portable tests/test_ci.py` passes too, as CI's Windows job runs it.
    - `factory.py accept` passes the three `checks.md` sections (R2, R10, R11).
    - `uv run --quiet --script scripts/sdlc.py config` shows `git.pr_checks: ["linux", "windows"]` and the `pr_rest` chain, with neither in `warnings`.

    The person's checks, which can't run unattended here:
    - **This change's own merge to `main`.** This is the first live run of the new workflow. In its run, `scope` concludes success and prints `skip=true` naming the pull request and tree, `linux` and `windows` show as skipped, and `sdlc.py stat
    - **The first pull-request landing after this one.** `factory.py pr-check` shows `required checks: met`. The tip's gate record says `Scope: pr_rest`, with no `Remote:` line and no run on the mirror. The change lands `gate=pr`. The push to `
    - **A direct landing (`yes, land it directly`) or `/sdlc:publish` afterwards.** `linux` and `windows` run in full on `main`.

    ?? .sdlc/work/
    fdb960b3 Close 708-pr-landing-remote-check-is-the-gate
    26e8c322 A pull-request landing lets the remote check be its gate
    89ee9ef9 Close 706-ci-register-test-stays-off-github

### Call 2

Command:
    cat .github/workflows/check.yml && cat tests/test_ci.py && cat .sdlc/config.toml && ls tests/*.py | head -80
Exit: 0
Stages: 0 0
Output:
    tests/test_gate_queue.py
    tests/test_git_harness.py
    tests/test_git_reads.py
    tests/test_git_template.py
    tests/test_groom.py
    tests/test_groups.py
    tests/test_hand_gate.py
    tests/test_harness.py
    tests/test_holding.py
    tests/test_host_cases.py
    tests/test_impact_gate.py
    tests/test_inbox.py
    tests/test_indicators.py
    tests/test_intake.py
    tests/test_land_direct_train.py
    tests/test_land_pr.py
    tests/test_land.py
    tests/test_lifecycles.py
    tests/test_machine.py
    tests/test_metrics.py

### Call 3

Command:
    head -40 tests/test_failed_gate.py && grep -n "CI_RED\|CI_GREEN\|def ci_state" -A3 scripts/*.py | head -50 && grep -n "def test_ci_state_classifies_runs" -A40 tests/test_base_ci.py && head -30 tests/failed_gate.py && grep -rn "yaml" pyproject.toml
Exit: 0
Output:
    (`SDLC_RED_ATTEMPT`).
    The record keeps the last lines of that attempt's output, indented by four spaces, which here end
    with pytest's `FAILED <id>` lines and its summary.

    The ids are named only when the attempt's tail holds pytest's summary with `N failed` and no
    error, and exactly `N` distinct `FAILED` ids, each cut at ` - ` or the end of its line, or, for a
    remote run (`tests/remote_gate.py`), when the tail holds the remote gate's own failures block
    (`REMOTE_FAILURES`, up to `REMOTE_RED`'s line), every shard's `FAILED` lines once, where the tail's
    summaries are one shard's alone (645): then the block's ids are named, once each, unless it is cut
    (`... and <k> more`), names an error, a ruff finding or a file to reformat, or no `FAILED` line.
    Anything else (a variable unset, a file or attempt that can't be read, a ruff, format or validate
    failure, which stops `check.sh` before pytest, fewer or more ids than the count) names none, and
    the whole check runs. Standard library alone; it writes nothing.
    """

    from __future__ import annotations

    import os
    import re
    import sys

### Call 4

Command:
    grep -n "pr_checks\|pr_rest\|land_remote\|check.yml\|CI on\|mirror" .sdlc/SDLC.md docs/CONTRIBUTING.md | head -60
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:272:`[commands] land_remote`, is `remote_gate.py run --full`: the runners run the whole of pytest,
    docs/CONTRIBUTING.md:292:The mirror's Actions budget is watched too (602), so a spent one never comes as a surprise. Before
    docs/CONTRIBUTING.md:293:its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
    docs/CONTRIBUTING.md:300:`SDLC-REMOTE-WARN: the gate mirror's Actions budget …`, saying when and how much a raise would
    docs/CONTRIBUTING.md:315:reviewers' own commands, acceptance checks and ship by hand. CI's `check.yml` is unchanged.
    docs/CONTRIBUTING.md:316:Nothing the helper prints names the mirror, since a gate record's tail is committed with the
    docs/CONTRIBUTING.md:321:1. **Give the mirror this tree's `gate.yml`.** A dispatch runs the workflow file on the mirror's
    docs/CONTRIBUTING.md:324:   checkout of the mirror: `cp <path-to-clone>/.github/workflows/gate.yml .github/workflows/ &&
    docs/CONTRIBUTING.md:326:2. **Protect the mirror's `main`:** a branch rule that refuses force pushes and deletions, so the
    docs/CONTRIBUTING.md:328:3. **Name the mirror:** `git config gate.mirror <owner>/<name>`, with `gh auth login` done for an
    docs/CONTRIBUTING.md:329:   account that can push to it. The mirror must be a private repo: the scratch commit carries the
    docs/CONTRIBUTING.md:331:   (`gh api repos/<owner>/<name> --jq .private`) and refuses, falling back, a mirror that isn't
    docs/CONTRIBUTING.md:332:   private or that it can't read. Unset it (`git config --unset gate.mirror`) and every gate
    docs/CONTRIBUTING.md:545:form, `./check.sh --round --remote`, needs the network and the clone's `gate.mirror`, but never
    docs/CONTRIBUTING.md:565:| `scripts/ci_reading.py` | CI on the base branch's tip, read through the tracker and cached, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    docs/CONTRIBUTING.md:602:- `sync(change)`: mirror the change as it is now, returning `{"issue", "done", "skipped",
    docs/CONTRIBUTING.md:604:- `archive(change)`: the final mirror at close, read back: `(where, None)` or `(None, why)`;
    docs/CONTRIBUTING.md:607:- `ci(branch, sha, timeout)`, optional: CI on commit `sha` of `branch`, reading the network within
    docs/CONTRIBUTING.md:653:  `pending`), which close reduces to the base's `[git] pr_checks` (708); without it every named
    docs/CONTRIBUTING.md:758:values: mirror these exactly, and never touch one that isn't there). A tracker never imports

### Call 5

Command:
    sed -n 60,100p .sdlc/SDLC.md && echo ---- && sed -n 150,165p docs/CONTRIBUTING.md && echo ---- && sed -n 220,240p docs/CONTRIBUTING.md && echo ---- && sed -n 60,101p tests/test_base_ci.py && grep -n "CI_RED\|def ci_state" -A15 scripts/trackers/github.py | head -50
Exit: 0
Stages: 0 0
Output:
    226-    there are none. Pure, so it is tested on every platform."""
    227-    if not runs:
    228-        return "unknown", "no workflow run on this commit"
    229-    done = [r for r in runs if r.get("status") == "completed"]
    230:    if any(r.get("conclusion") in CI_RED for r in done):
    231-        return "red", None
    232-    return ("pending" if len(done) < len(runs) else "green"), None
    233-
    234-
    235-def json_arrays(text: str) -> list:
    236-    """The JSON arrays `text` holds one after another, as `gh api --paginate` prints a list's
    237-    pages, joined into one list; raises `ValueError` on anything else."""
    238-    decoder, at, out = json.JSONDecoder(), 0, []
    239-    while True:
    240-        while at < len(text) and text[at].isspace():
    241-            at += 1
    242-        if at == len(text):
    243-            return out
    244-        page, at = decoder.raw_decode(text, at)
    245-        if not isinstance(page, list):

### Call 6

Command:
    sed -n '/dependency-groups/,/^$/p' pyproject.toml; uv run --group dev python -c "import yaml; print(yaml.__version__)"; grep -rn "import yaml" tests scripts | head; cat tests/conftest.py | grep -n "sys.path\|pythonpath" ; grep -n "pythonpath\|testpaths" pyproject.toml
Exit: 0
Output:
    # only, never a script's.
    dev = [
      "pytest>=8",
      "pytest-xdist>=3.2",
      "playwright>=1.49",
      "ruff>=0.6",
      "python-frontmatter>=1.1",
      "PyYAML>=6.0",
    ]

    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 36ms
    6.0.3
    tests/test_remote_gate.py:31:import yaml
    tests/test_defaults.py:439:    import yaml
    tests/test_defaults.py:451:    import yaml
    scripts/sdlc.py:75:import yaml
    491:        # (`test_spawn_git.py`), where `tests/` isn't on `sys.path`.
    35:testpaths = ["tests"]

### Call 7

Command:
    sed -n 1,60p tests/test_remote_gate.py | grep -n "import\|spec_from\|load" ; grep -n "gh\b\|def _gh\|subprocess.run" tests/remote_gate.py | head -20; grep -n "github.event\|GITHUB_" tests/remote_gate.py .github/workflows/gate.yml | head
Exit: 0
Stages: 1 0
Output:
    47:repo at close. Every `gh` call goes to github.com, the host the push always reaches: `--hostname
    48:github.com` on each `gh api`, and `GH_HOST=github.com` over the caller's for the `--repo` calls.
    59:its tests' seconds; after a run that reached its tests, `run` reads them from `gh run view --log`
    81:note `status` shows. The figures come from the mirror owner's budgets and month's usage, two `gh
    125:# A git or gh call that hangs is a fault of the remote's, never a red build.
    139:# What `gh run view --log-failed` puts before each line, and what the runner's colours add.
    144:# Where every `gh` call goes, whatever host the caller's `gh` defaults to (567 R14).
    310:        weigh: dict[str, float] = {p: times[p] if p in times else s * rate for p, s in files}
    312:        weigh = dict(files)
    314:    weight = {path: 0 if path in light else weigh[path] * share.get(path, 1.0) for path, _ in files}
    431:    done = subprocess.run(
    457:        code = subprocess.run(argv, cwd=root, env=run_env).returncode
    472:    """What a run, as `gh run view --json status,conclusion,jobs` gives it, says: None while it
    549:    """The lines of the gate steps in `gh run view --log-failed`'s `log`, each `<job>\\t<step>\\t
    551:    which gh prints when it can't place a line, is kept."""
    562:    """The `{file: seconds}` the shards' `TIME_TAG` lines in `gh run view --log`'s `log` give,
    563:    read from the `pytest` step's lines (or `UNKNOWN STEP`'s, when gh can't place them), each a
    640:    """Write `rows` to `path` whole, through a temp file beside it, less those older than
    653:    """The forecast's figures (602 R2) at `at` from `billing` (`{budget, net, through,
    661:    through = billing.get("through")

### Call 8

Command:
    grep -rn "failed_gate\.py\|remote_gate\.py" --include=*.py --include=*.md --include=*.toml --include=*.sh --include=*.yml . | grep -v "^./.sdlc/work\|^./tests/test_remote_gate\|^./tests/test_failed_gate\|^./tests/remote_gate.py\|^./tests/failed_gate.py" | cut -c1-200 | head -40; grep -n "requires-python" pyproject.toml
Exit: 0
Output:
    tests/remote_gate.py:120:# test_remote_gate.py).
    tests/remote_gate.py:1322:    print("usage: remote_gate.py run [--full | --failed] | budget [--fresh] | shard <i> <n>",
    tests/round_gate.py:11:land_rest`, which this repo no longer sets (565). On GitHub Actions, `tests/remote_gate.py`
    tests/test_failed_gate.py:1:"""564 R11: `tests/failed_gate.py`, the reader `./check.sh --failed` and `conftest.py`'s `--failed`
    tests/impact_gate.py:17:carried the map the helper checked: `remote_gate.py`); set but empty, no map, as every test's own
    tests/impact_gate.py:52:    "tests/failed_gate.py",
    tests/impact_gate.py:53:    "tests/remote_gate.py",
    tests/impact_gate.py:104:    """The map at `path`, or the one a carried file holds under `map` (`remote_gate.py`); None
    tests/test_round_gate.py:211:case "$*" in *"python tests/failed_gate.py") exec "$STUB_PYTHON" tests/failed_gate.py ;; esac
    tests/test_round_gate.py:215:case "$*" in *remote_gate.py*) exit "${STUB_EXIT:-0}" ;; esac
    tests/test_round_gate.py:232:    for name in ("check.sh", "tests/failed_gate.py"):
    tests/test_round_gate.py:301:HELPER = f"{UV}python tests/remote_gate.py run"
    tests/test_round_gate.py:362:    """572 R10: `./check.sh --failed --remote` asks `failed_gate.py` first; when it names ids,
    tests/test_round_gate.py:374:    """572 R10: when `failed_gate.py` names no ids, `./check.sh --failed --remote` runs every step
    tests/test_round_gate.py:461:NAMED = ["tests/test_failed_gate.py::test_the_attempt_named_is_the_one_read",
    tests/test_round_gate.py:462:         "tests/test_failed_gate.py::test_a_decorated_summary_with_a_duration_reads"]  # fmt: skip
    tests/test_round_gate.py:519:    """A real pytest run of `tests/test_failed_gate.py` with `args`, in a process of its own, the
    tests/test_round_gate.py:525:         "tests/test_failed_gate.py"],
    tests/test_round_gate.py:544:    gone = ["tests/test_failed_gate.py::test_not_written_yet"]
    7:requires-python = ">=3.11"

### Call 9

Command:
    sed -n 40,70p tests/impact_gate.py; sed -n 205,230p tests/test_impact_gate.py; grep -n "def cmd_config" -A30 scripts/sdlc.py | grep -n "warn\|print\|json" | head
Exit: 0
Stages: 0 0 0
Output:
            assert gate in impact_gate.REACHES_ALL
            assert sorted(found - set(impact_gate.REACHES_ALL)) == [], gate


    # R4


    @pytest.mark.parametrize("mode", ["plain", "failed", "static", "rest"])
    def test_only_a_round_reads_the_map(tmp_path: Path, mode: str) -> None:
        """R4: with a usable map that would cut every test here, a plain run, `--failed`, `--static`
        and `--rest` each collect exactly what they collect with none."""
        ids = [*_ids(TARGET), *_ids(RETRO)]
        held = {i: [impact_gate.file_of(i)] for i in ids}
        path = _write(tmp_path / "map.json", _map(held, ["README.md", TARGET, RETRO]))
        told = {impact_gate.MAP_ENV: str(path), "SDLC_CHANGED": "README.md"}
        assert impact_gate.ruling(told, ROOT)[0] is not None, "the map would narrow a round"
    4:1060-    cfg, warnings, parsed = load_config(root)
    12:1068-    # Not warned about: the defaults name two places a CLAUDE.md can be, and a repo has one.
    21:1077-        warnings += [
    27:1083-    warnings += problems

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py config | head -60; grep -n "pr_checks\|pr_rest" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/714-pr-landings-run-the-suite-once/guide/review.md"
        },
        "policy": {
          "path": "AGENTS.md",
          "exists": true,
          "source": "host"
        },
        "health": {
          "path": ".sdlc/HEALTH.md",
          "exists": false,
          "source": "host"
    296:        # What a pull request's named checks (`[git] pr_checks`) leave out, run once at a factory
    299:        "pr_rest": None,
    446:        "pr_checks": [],
    719:    if cfg["git"]["pr_checks"] and cfg["git"]["land"] != "pr":
    720:        warnings.append('git.pr_checks is set with no [git] land = "pr": nothing reads it')
    792:            elif (section, key) == ("git", "pr_checks"):
    1147:        # `land`, `direct` and `pr_checks` only once set, so a host that never set them sees
    1152:            if (k, v) not in (("land", LAND_MODES[0]), ("direct", None), ("pr_checks", []))

### Call 11

Command:
    cat >> tests/test_ci.py <<'EOF'


    # ---------------------------------------------------------------- 714: the suite runs once


    CHECK_YML = WORKFLOWS / "check.yml"
    CONFIG = ROOT / ".sdlc" / "config.toml"
    ON_BASE = "github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch)"  # fmt: skip
    SUITE_IF = f"${{{{ !cancelled() && !({ON_BASE} && needs.scope.outputs.skip == 'true') }}}}"
    SCOPE_PERMISSIONS = {"contents": "read", "pull-requests": "read", "checks": "read"}


    def _workflow() -> dict:
        import yaml

        return yaml.safe_load(CHECK_YML.read_text(encoding="utf-8"))


    def _suite_jobs(jobs: dict) -> list[str]:
        """The jobs that wait for `scope`, the ones that run the suite."""
        return sorted(name for name, job in jobs.items() if job.get("needs") in ("scope", ["scope"]))


    def test_pr_checks_name_the_suite_jobs() -> None:
        """714 R1: the checks a pull request's landing waits for are exactly the suite's jobs."""
        import tomllib

        named = tomllib.loads(CONFIG.read_text(encoding="utf-8"))["git"]["pr_checks"]
        assert named == ["linux", "windows"]
        assert sorted(named) == _suite_jobs(_workflow()["jobs"])


    def test_the_scope_job_reads_and_never_fails_the_run() -> None:
        """714 R3: `scope` runs only on a push to the base branch, never turns the run red, reads and
        nothing more, and hands GitHub's context to the script through `env:` alone."""
        import yaml

        flow = _workflow()
        assert flow["permissions"] == {"contents": "read"}
        scope = flow["jobs"]["scope"]
        assert scope["if"] == ON_BASE
        assert scope["continue-on-error"] is True
        assert scope["permissions"] == SCOPE_PERMISSIONS
        checkout = flow["jobs"]["linux"]["steps"][0]["uses"]
        assert checkout.startswith("actions/checkout@")
        first = scope["steps"][0]
        assert first["uses"] == checkout
        assert first["with"]["persist-credentials"] is False
        runs = [step["run"] for step in scope["steps"] if "run" in step]
        assert runs == ["python3 tests/ci_skip.py"]
        decide = next(step for step in scope["steps"] if "run" in step)
        assert {"DEFAULT_BRANCH", "GH_TOKEN"} <= set(decide["env"])
        assert scope["outputs"]["skip"] == f"${{{{ steps.{decide['id']}.outputs.skip }}}}"
        assert not any("${{" in run for run in runs)
        assert "secrets." not in yaml.safe_dump(scope)


    @pytest.mark.parametrize("name", ["linux", "windows"])
    def test_a_suite_job_skips_only_on_a_matched_push_to_the_base(name: str) -> None:
        """714 R4: a suite job waits for `scope` and skips only on a push to the base branch that
        `scope` positively matched; nothing else in it reads `scope`."""
        import yaml

        job = dict(_workflow()["jobs"][name])
        assert job.pop("needs") == "scope"
        assert job.pop("if") == SUITE_IF
        assert "needs.scope" not in yaml.safe_dump(job)


    # The decision itself (R5 to R8), on a stand-in for GitHub.

    PUSHED, HEAD, TREE = "a" * 40, "b" * 40, "c" * 40
    CONFIGURED = '[git]\npr_checks = ["linux", "windows"]\n'


    def _pull(**over) -> dict:
        pull = {
            "number": 7,
            "merged_at": "2026-12-30T10:00:00Z",
            "merge_commit_sha": PUSHED,
            "base": {"ref": "main"},
            "head": {"sha": HEAD, "ref": "714-pr-landings-run-the-suite-once"},
        }
        return {**pull, **over}


    def _check(name: str, conclusion: str | None = "success", status: str = "completed",
               app: str = "github-actions") -> dict:  # fmt: skip
        return {"name": name, "status": status, "conclusion": conclusion, "app": {"slug": app}}


    class GitHub:
        """A stand-in reader: the JSON each `gh api` path gives, and each path asked."""

        def __init__(self, pulls=None, trees=None, checks=None) -> None:
            self.pulls = [_pull()] if pulls is None else pulls
            self.trees = {PUSHED: TREE, HEAD: TREE} if trees is None else trees
            self.checks = [_check("linux"), _check("windows")] if checks is None else checks
            self.asked: list[str] = []

        def __call__(self, path: str):
            self.asked.append(path)
            if path == f"repos/o/r/commits/{PUSHED}/pulls":
                return self.pulls
            if path.startswith(f"repos/o/r/commits/{HEAD}/check-runs?"):
                return {"total_count": len(self.checks), "check_runs": self.checks}
            sha = path.removeprefix("repos/o/r/commits/")
            if sha in self.trees:
                return {"sha": sha, "commit": {"tree": {"sha": self.trees[sha]}}}
            raise AssertionError(f"unexpected read: {path}")


    def _decide(read, *, event="push", ref="refs/heads/main", config=CONFIGURED):
        import ci_skip

        return ci_skip.decide(event=event, ref=ref, base="main", sha=PUSHED, repo="o/r",
                              config=config, read=read)  # fmt: skip


    def test_decide_skips_only_a_tested_merge() -> None:
        """714 R5: only a merged pull request onto the base, its merge the pushed commit, its head
        another commit with the same tree, and every named check a success from GitHub Actions on
        that head, skips; each condition left out runs."""
        skip, why = _decide(GitHub())
        assert skip is True, why
        release = _pull(head={"sha": HEAD, "ref": "sdlc-release"})
        assert _decide(GitHub(pulls=[release]))[0] is True, "a release is matched like any other"
        runs = {
            "no pr_checks": dict(config="[git]\n"),
            "empty pr_checks": dict(config="[git]\npr_checks = []\n"),
            "pr_checks not strings": dict(config="[git]\npr_checks = [1]\n"),
            "pr_checks not a list": dict(config='[git]\npr_checks = "linux"\n'),
            "no pull request": dict(read=GitHub(pulls=[])),
            "not merged": dict(read=GitHub(pulls=[_pull(merged_at=None)])),
            "onto another base": dict(read=GitHub(pulls=[_pull(base={"ref": "dev"})])),
            "another merge": dict(read=GitHub(pulls=[_pull(merge_commit_sha="d" * 40)])),
            "a direct landing": dict(
                read=GitHub(pulls=[_pull(head={"sha": PUSHED, "ref": "x"})],
                            trees={PUSHED: TREE})),  # fmt: skip
            "another tree": dict(read=GitHub(trees={PUSHED: TREE, HEAD: "e" * 40})),
            "a check missing": dict(read=GitHub(checks=[_check("linux")])),
            "a check skipped": dict(read=GitHub(checks=[_check("linux"), _check("windows", "skipped")])),
            "a check neutral": dict(read=GitHub(checks=[_check("linux"), _check("windows", "neutral")])),
            "a check pending": dict(
                read=GitHub(checks=[_check("linux"), _check("windows", None, "in_progress")])),
            "a check failed": dict(read=GitHub(checks=[_check("linux"), _check("windows", "failure")])),
            "a check by another app": dict(
                read=GitHub(checks=[_check("linux"), _check("windows", app="someone")])),
            "a failed run beside a passed": dict(
                read=GitHub(checks=[_check("linux"), _check("windows"), _check("windows", "failure")])),
        }
        for case, given in runs.items():
            read = given.pop("read", None) or GitHub()
            skip, why = _decide(read, **given)
            assert skip is False and why, case


    @pytest.mark.parametrize(
        "event, ref",
        [("push", "refs/heads/714-x"), ("workflow_dispatch", "refs/heads/main"),
         ("push", "refs/tags/v1.0.0"), ("push", "refs/heads/main-old")],
    )  # fmt: skip
    def test_off_the_base_push_nothing_is_read(event: str, ref: str) -> None:
        """714 R6: off a push to the base branch the suite runs, and GitHub is never read."""

        def read(path: str):
            raise AssertionError(f"read {path}")

        skip, why = _decide(read, event=event, ref=ref, config="not toml [")
        assert skip is False and why


    def _env(tmp_path: Path) -> dict:
        out = tmp_path / "github_output"
        out.write_text("", encoding="utf-8", newline="\n")
        return {
            "GITHUB_EVENT_NAME": "push",
            "GITHUB_REF": "refs/heads/main",
            "GITHUB_SHA": PUSHED,
            "GITHUB_REPOSITORY": "o/r",
            "DEFAULT_BRANCH": "main",
            "GITHUB_OUTPUT": str(out),
        }


    def _main(tmp_path: Path, read, config: str = CONFIGURED) -> tuple[int, str]:
        import ci_skip

        path = tmp_path / "config.toml"
        path.write_text(config, encoding="utf-8", newline="\n")
        env = _env(tmp_path)
        code = ci_skip.main(env=env, read=read, config=path)
        return code, Path(env["GITHUB_OUTPUT"]).read_text(encoding="utf-8")


    def test_a_failed_lookup_runs_the_suite(tmp_path: Path, monkeypatch) -> None:
        """714 R7: a gh that exits non-zero or prints what can't be used, a missing field, a config
        that won't parse and any exception each give `skip=false` and exit 0."""
        import subprocess

        import ci_skip

        def gh(code: int, out: str):
            def run(argv, **kw):
                assert argv[:2] == ["gh", "api"] and kw.get("encoding") == "utf-8"
                return subprocess.CompletedProcess(argv, code, out, "boom")

            return run

        def raises(path: str):
            raise RuntimeError("down")

        for run in (gh(1, "[]"), gh(0, "not json"), gh(0, '{"message": "Not Found"}')):
            monkeypatch.setattr(ci_skip.subprocess, "run", run)
            assert _main(tmp_path, ci_skip.gh_read) == (0, "skip=false\n")
        missing = GitHub(trees={PUSHED: TREE, HEAD: TREE})
        missing.checks = [{"name": "linux"}, {"name": "windows"}]
        cases = [
            (raises, CONFIGURED),
            (GitHub(pulls=[{"number": 7}]), CONFIGURED),
            (GitHub(pulls={"message": "Not Found"}), CONFIGURED),
            (missing, CONFIGURED),
            (GitHub(), "[git\npr_checks = ["),
        ]
        for read, config in cases:
            assert _main(tmp_path, read, config) == (0, "skip=false\n"), read


    def test_the_scope_step_writes_one_output_line(tmp_path: Path, capsys) -> None:
        """714 R8: one `skip=` line to `GITHUB_OUTPUT`, and one line saying why: the pull request,
        the shared tree and the checks on a skip, else the first condition that failed."""
        assert _main(tmp_path, GitHub()) == (0, "skip=true\n")
        said = capsys.readouterr().out.splitlines()
        assert len(said) == 1 and "#7" in said[0] and TREE in said[0], said
        assert "linux" in said[0] and "windows" in said[0]
        other = GitHub(trees={PUSHED: TREE, HEAD: "e" * 40})
        assert _main(tmp_path, other) == (0, "skip=false\n")
        said = capsys.readouterr().out.splitlines()
        assert len(said) == 1 and "tree" in said[0], said
    EOF
    uv run --group dev ruff format tests/test_ci.py && uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    1 file reformatted

    tests/test_ci.py:318: ModuleNotFoundError
    =========================== short test summary info ============================
    FAILED tests/test_ci.py::test_pr_checks_name_the_suite_jobs - KeyError: 'pr_c...
    FAILED tests/test_ci.py::test_the_scope_job_reads_and_never_fails_the_run - K...
    FAILED tests/test_ci.py::test_a_suite_job_skips_only_on_a_matched_push_to_the_base[linux]
    FAILED tests/test_ci.py::test_a_suite_job_skips_only_on_a_matched_push_to_the_base[windows]
    FAILED tests/test_ci.py::test_decide_skips_only_a_tested_merge - ModuleNotFou...
    FAILED tests/test_ci.py::test_off_the_base_push_nothing_is_read[push-refs/heads/714-x]
    FAILED tests/test_ci.py::test_off_the_base_push_nothing_is_read[workflow_dispatch-refs/heads/main]
    FAILED tests/test_ci.py::test_off_the_base_push_nothing_is_read[push-refs/tags/v1.0.0]
    FAILED tests/test_ci.py::test_off_the_base_push_nothing_is_read[push-refs/heads/main-old]
    FAILED tests/test_ci.py::test_a_failed_lookup_runs_the_suite - ModuleNotFound...
    FAILED tests/test_ci.py::test_the_scope_step_writes_one_output_line - ModuleN...
    11 failed, 5 passed in 0.49s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    tests/test_ci.py:189: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_ci.py::test_pr_checks_name_the_suite_jobs - KeyError: 'pr_c...
    FAILED tests/test_ci.py::test_the_scope_job_reads_and_never_fails_the_run - K...
    FAILED tests/test_ci.py::test_a_suite_job_skips_only_on_a_matched_push_to_the_base[linux]
    FAILED tests/test_ci.py::test_a_suite_job_skips_only_on_a_matched_push_to_the_base[windows]
    4 failed, 12 passed in 0.29s

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".github/workflows/check.yml")
    t = p.read_text()
    old_head = """# The gate off the author's machine. Linux runs what ./check.sh runs but `claude plugin validate`,
    # whose CLI no runner has, with Chromium installed so the `browser` tests run rather than skip;
    # Windows runs the tests marked `portable`, the ones that must pass there too. Nothing here pushes:
    # it runs on the branch pushes close, release and /sdlc:publish make (not on the tag pushed after,
    # which names a commit already checked), or by hand on a branch someone pushed
    # (`gh workflow run check.yml --ref <branch>`).
    """
    new_head = """# The gate off the author's machine. Linux runs what ./check.sh runs but `claude plugin validate`,
    # whose CLI no runner has, with Chromium installed so the `browser` tests run rather than skip;
    # Windows runs the tests marked `portable`, the ones that must pass there too. Nothing here pushes:
    # it runs on the branch pushes close, release and /sdlc:publish make (not on the tag pushed after,
    # which names a commit already checked), or by hand on a branch someone pushed
    # (`gh workflow run check.yml --ref <branch>`). On a push to the base branch alone, `scope` asks
    # tests/ci_skip.py whether GitHub's merge of a pull request made it with the tree its head passed
    # `linux` and `windows` on (714); only its positive `true` skips them, and only on that push.
    """
    assert old_head in t
    t = t.replace(old_head, new_head)
    old_jobs = """jobs:
      linux:
        runs-on: ubuntu-latest
    """
    new_jobs = """jobs:
      scope:
        if: github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch)
        runs-on: ubuntu-latest
        # A lookup that fails leaves `skip` unset, which runs the suite, and never turns the run red.
        continue-on-error: true
        permissions:
          contents: read
          pull-requests: read
          checks: read
        outputs:
          skip: ${{ steps.decide.outputs.skip }}
        steps:
          - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1 # v7.0.1
            with:
              persist-credentials: <redacted>
          - id: decide
            env:
              DEFAULT_BRANCH: ${{ github.event.repository.default_branch }}
              GH_TOKEN: <redacted> github.token }}
            run: python3 tests/ci_skip.py

      # A skipped required check counts as passed, so each test job repeats the push-to-base test
      # itself: nothing `scope` says can skip one on a pull request's branch.
      linux:
        needs: scope
        if: ${{ !cancelled() && !(github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) && needs.scope.outputs.skip == 'true') }}
        runs-on: ubuntu-latest
    """
    assert old_jobs in t
    t = t.replace(old_jobs, new_jobs)
    old_win = """  windows:
        runs-on: windows-latest
    """
    new_win = """  windows:
        needs: scope
        if: ${{ !cancelled() && !(github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) && needs.scope.outputs.skip == 'true') }}
        runs-on: windows-latest
    """
    assert old_win in t
    t = t.replace(old_win, new_win)
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     .github/workflows/check.yml |  31 +++++-
     tests/test_ci.py            | 246 ++++++++++++++++++++++++++++++++++++++++++++
     2 files changed, 276 insertions(+), 1 deletion(-)

### Call 14

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/config.toml")
    t = p.read_text()
    old = '''land = "pr"
    direct = "admin"
    '''
    new = '''land = "pr"
    direct = "admin"
    # The checks a pull request's landing waits for, which `main`'s ruleset also requires: check.yml's
    # suite jobs (714). They gate the landing with `pr_rest`, in place of `land_remote`.
    pr_checks = ["linux", "windows"]
    '''
    assert old in t
    t = t.replace(old, new)
    old = '''  ".github/workflows/",
      "tests/remote_gate.py",
    '''
    new = '''  ".github/workflows/",
      "tests/remote_gate.py",
      "tests/ci_skip.py",
    '''
    assert old in t
    t = t.replace(old, new)
    old = "check.sh, the workflows and\n# the remote round gate's helper are the gates themselves, local, remote and CI;"
    assert old in t, "comment"
    t = t.replace(old, "check.sh, the workflows, the\n# remote round gate's helper and CI's skip decision are the gates themselves, local, remote and CI;")
    p.write_text(t)
    EOF
    sed -n '/^\[review\]/,/^sensitive/p' .sdlc/config.toml; uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -3; uv run --quiet --script scripts/sdlc.py config | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['git']['pr_checks'], d['commands']['pr_rest'], d.get('warnings'))"
Exit: 0
Stages: 0 0
Output:
    [review]
    # Changes here get the deep review. The manifests decide what installs. The shared settings hold
    # the permissions and attribution. The trackers touch a host's GitHub. check.sh, the workflows, the
    # remote round gate's helper and CI's skip decision are the gates themselves, local, remote and CI; the helper also
    # pushes a scratch commit to the gate mirror with no question before it. Close, the push, the main
    # lock, the register's own code (which close files through) and the factory's landing are where a
    # mistake costs a host's work or history.
    sensitive = [
    ................                                                         [100%]
    16 passed in 8.71s
    ['linux', 'windows'] claude plugin validate --strict . && claude plugin validate --strict plugins/factory []

### Call 15

Command:
    sed -n 63,72p .sdlc/config.toml
Exit: 0
Output:
    [review]
    # Changes here get the deep review. The manifests decide what installs. The shared settings hold
    # the permissions and attribution. The trackers touch a host's GitHub. check.sh, the workflows, the
    # remote round gate's helper and CI's skip decision (tests/ci_skip.py) are the gates themselves,
    # local, remote and CI; the round gate's helper also pushes a scratch commit to the gate mirror
    # with no question before it. Close, the push, the main
    # lock, the register's own code (which close files through) and the factory's landing are where a
    # mistake costs a host's work or history.
    sensitive = [
      ".claude-plugin/",

### Call 16

Command:
    uv run --group dev pytest -q tests/test_base_ci.py -k classifies 2>&1 | tail -2; git grep -n "land_remote\|check.yml\|CI's gate\|every branch push\|Every landing's gate" -- '*.md' ':!.sdlc/work' | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:585:  `land_remote`, `land_rest`, a reused round gate and `bisect_check` never run there; a red
    docs/REFERENCE.md:835:round's `[commands] round_remote`, `factory.py check`'s, a landing's `land_remote` and a bisect's
    docs/REFERENCE.md:990:above). `commands.land_remote` and `commands.bisect_remote` are `check` and `bisect_check` run
    docs/REFERENCE.md:992:full (no reuse, no `land_rest`, no bisect, no leak), `land_remote` runs first, and where a prefix
    docs/REFERENCE.md:998:`Remote: land_remote` or `Remote: bisect_remote`; a fallback's says none, and in its place
    docs/REFERENCE.md:1000:remote printed (up to ` The gate to run here`), or `no reason printed`. A `land_remote` pass is
    docs/REFERENCE.md:3231:how the landings were gated (484): `kinds`, each `Sdlc-Landed` `gate=` (`full`, a `land_remote`
    docs/REFERENCE.md:3237:`land_remote`'s, the full attempts a `land_remote` decided (their `Remote: land_remote` line,
    docs/REFERENCE.md:3575:that covered the change: `full` (`check` ran on its own stacked commit, or `commands.land_remote`
    docs/REFERENCE.md:3576:passed in its place, its attempt `Remote: land_remote`: `gate=` says what ran, never where),
    docs/REFERENCE.md:3759:before its review, and `check` on every change a landing gates (`land_remote` first when set and
    docs/REFERENCE.md:3877:`[commands] round_remote`, a landing's `land_remote` and a bisect's `bisect_remote` a
    plugins/factory/README.md:282:  `check`'s place (`Scope: pr_rest`, bisected by itself), never `check`, a reuse or `land_remote`;
    plugins/factory/README.md:510:  decided ends its lines before `Build:` with `Remote: round_remote` (`Remote: land_remote` and
    plugins/factory/README.md:540:  land_remote` on the base branch, a landing gate that would run `check` in full (no reuse, no
    plugins/factory/README.md:543:  gate's share; a `land_remote` pass covers the train as a `check` pass does, and lands
    plugins/factory/README.md:550:  here, as `land_remote`'s does to `check`. A remote runs first only when it pays (575): where
    plugins/factory/README.md:566:  `land_remote`). The loop
    plugins/factory/README.md:829:  `shots` row, a remote gate (`round_remote`, `land_remote`, `bisect_remote`) a `remote-gate`
    plugins/factory/skills/land/steps.md:48:  `build/land-<n>.gate.md`; `commands.land_remote` first, 75 runs `check` (a `Remote:` line). A red

### Call 17

Command:
    sed -n 78,90p docs/CONTRIBUTING.md; echo ----; sed -n 305,318p docs/CONTRIBUTING.md; echo ---; sed -n 140,150p docs/CONTRIBUTING.md
Exit: 0
Output:
    gate's share, so other changes' gates and agents start beside it, and its rows of the machine's
    use (`step: remote-gate`) never size a gate that runs here.

    What still runs here: the validates, a gate whose remote couldn't run, the builder's and
    reviewers' own commands, acceptance checks and ship by hand. CI's `check.yml` is unchanged.
    Nothing the helper prints names the mirror, since a gate record's tail is committed with the
    change and reaches the public repo at close.

    ---
    alone. A new module-level cache in a script is emptied there too (`RESET`), or the test that
    reads the scripts fails.

    A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
    round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
    machine* below), and, when that couldn't run, on `./check.sh --round` here, its `[commands]
    round_check` (567). `./check.sh --round` (445) is the same steps, with pytest told `--round`, under
    which `tests/conftest.py` leaves out the
    `tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths

### Call 18

Command:
    sed -n 66,92p .sdlc/SDLC.md
Exit: 0
Output:
    (`tests/round_gate.py`), and, with a current impact map, every test none of whose reads the
    round changed (`tests/impact_gate.py`, rebuilt by hand: docs/CONTRIBUTING.md, *The gate*), with
    its lint, format check and pytest run on GitHub Actions on the private mirror the clone's `git
    config gate.mirror` names, and the validates here, holding one agent slot while it waits. It
    needs the network but is never skipped: with no mirror set, or a remote that can't reach its gate
    steps, it exits 75 and the factory runs `./check.sh --round`,
    the `round_check`, here on a gate's share (docs/CONTRIBUTING.md, *The round gate off this
    machine*). A landing through a pull request is gated by CI's `linux` and `windows` on its pull
    request, the `[git] pr_checks` that `main`'s ruleset requires, and by the two validates at the
    tip, the `pr_rest`, with no run on the mirror (714). A direct landing's gate is the whole suite (no
    `land_rest`): `./check.sh --remote`, the `land_remote`, its pytest across the same runners and the
    validates here, and `./check.sh` here, the `check`, only when that exits 75. A red tip's bisected prefixes run `./check.sh --failed
    --remote`, the `bisect_remote`, falling back the same way to `./check.sh --failed`, the
    `bisect_check`: only the tests the tip's red record names as failed, or the whole check when it
    can't name them. Its pass only says which change is at fault; the tip is gated by the whole suite.
    A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
    whole suite on macOS before a change lands unless a remote can't run. Each remote runs first only
    when it pays (575): a step whose own past runs here in under twice its remote's measured overhead
    runs here instead. These gates run minutes against about a minute of overhead, so all stay
    remote.

### Call 19

Command:
    grep -n "^#" docs/CONTRIBUTING.md | sed -n 1,30p; awk 'length > 100 {print FILENAME": "FNR": "length}' .sdlc/SDLC.md
Exit: 0
Output:
    1:# Contributing to sdlc
    9:## Working from a clone
    40:### When a change lands
    77:## The gate
    230:### The round gate off this machine
    335:### A scratch folder for the suite
    361:### A test that can fail
    396:### The lifecycle tables
    439:## The skills' cases
    483:## How a change is made here
    519:## Design philosophy
    556:## Layout
    593:## Writing a tracker
    764:## Releasing
    .sdlc/SDLC.md: 70: 103
    .sdlc/SDLC.md: 86: 122
    .sdlc/SDLC.md: 111: 156

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/SDLC.md")
    t = p.read_text()
    reps = [
    ("""service. Ship's gate and CI's are `./check.sh` in full, CI's but on a push to `main` with the
    tree a pull request's checks passed (docs/CONTRIBUTING.md, *The gate*). A factory build round's gate is
    `./check.sh --round --remote`, the""",
    """service. Ship's gate and CI's are `./check.sh` in full, CI's but on a push to `main` with the
    tree a pull request's checks passed (docs/CONTRIBUTING.md, *The gate*). A factory build round's
    gate is `./check.sh --round --remote`, the"""),
    ("""`./check.sh --failed`, the `bisect_check`: only the tests the tip's red record names as failed, or the whole check when it
    can't name them.""",
    """`./check.sh --failed`, the `bisect_check`: only the tests the tip's red record names as failed,
    or the whole check when it can't name them."""),
    ]
    for a,b in reps:
        assert a in t
        t = t.replace(a,b)
    p.write_text(t)
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' .sdlc/SDLC.md; git diff .sdlc/SDLC.md | head -60
Exit: 0
Stages: 0 0
Output:
     needs the network but is never skipped: with no mirror set, or a remote that can't reach its gate
     steps, it exits 75 and the factory runs `./check.sh --round`,
     the `round_check`, here on a gate's share (docs/CONTRIBUTING.md, *The round gate off this
    -machine*). Every landing's gate is the whole suite (no `land_rest`): `./check.sh --remote`, the
    -`land_remote`, its pytest across the same runners and the validates here, and `./check.sh` here,
    -the `check`, only when that exits 75. A red tip's bisected prefixes run `./check.sh --failed
    ---remote`, the `bisect_remote`, falling back the same way to `./check.sh --failed`, the
    -`bisect_check`: only the tests the tip's red record names as failed, or the whole check when it
    -can't name them. Its pass only says which change is at fault; the tip is gated by the whole suite.
    +machine*). A landing through a pull request is gated by CI's `linux` and `windows` on its pull
    +request, the `[git] pr_checks` that `main`'s ruleset requires, and by the two validates at the
    +tip, the `pr_rest`, with no run on the mirror (714). A direct landing's gate is the whole suite (no
    +`land_rest`): `./check.sh --remote`, the `land_remote`, its pytest across the same runners and the
    +validates here, and `./check.sh` here, the `check`, only when that exits 75. A red tip's bisected
    +prefixes run `./check.sh --failed --remote`, the `bisect_remote`, falling back the same way to
    +`./check.sh --failed`, the `bisect_check`: only the tests the tip's red record names as failed,
    +or the whole check when it can't name them. Its pass only says which change is at fault; the tip is gated by the whole suite.
     A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
     whole suite on macOS before a change lands unless a remote can't run. Each remote runs first only
     when it pays (575): a step whose own past runs here in under twice its remote's measured overhead

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path(".sdlc/SDLC.md")
    lines = p.read_text().split("\n")
    s = next(i for i,l in enumerate(lines) if l.startswith("service. Ship's gate"))
    e = next(i for i,l in enumerate(lines) if "the tip is gated by the whole suite." in l)
    block = " ".join(lines[s:e+1])
    new = textwrap.wrap(block, 100, break_on_hyphens=False, break_long_words=False)
    lines[s:e+1] = new
    p.write_text("\n".join(lines))
    EOF
    awk 'length > 100 {print FILENAME": "FNR": "length}' .sdlc/SDLC.md; sed -n 66,95p .sdlc/SDLC.md
Exit: 0
Output:
    format check and pytest run on GitHub Actions on the private mirror the clone's `git config
    gate.mirror` names, and the validates here, holding one agent slot while it waits. It needs the
    network but is never skipped: with no mirror set, or a remote that can't reach its gate steps, it
    exits 75 and the factory runs `./check.sh --round`, the `round_check`, here on a gate's share
    (docs/CONTRIBUTING.md, *The round gate off this machine*). A landing through a pull request is gated
    by CI's `linux` and `windows` on its pull request, the `[git] pr_checks` that `main`'s ruleset
    requires, and by the two validates at the tip, the `pr_rest`, with no run on the mirror (714). A
    direct landing's gate is the whole suite (no `land_rest`): `./check.sh --remote`, the `land_remote`,
    its pytest across the same runners and the validates here, and `./check.sh` here, the `check`, only
    when that exits 75. A red tip's bisected prefixes run `./check.sh --failed --remote`, the
    `bisect_remote`, falling back the same way to `./check.sh --failed`, the `bisect_check`: only the
    tests the tip's red record names as failed, or the whole check when it can't name them. Its pass
    only says which change is at fault; the tip is gated by the whole suite.
    A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
    whole suite on macOS before a change lands unless a remote can't run. Each remote runs first only
    when it pays (575): a step whose own past runs here in under twice its remote's measured overhead
    runs here instead. These gates run minutes against about a minute of overhead, so all stay
    remote.

    #### Checks only a person runs

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md")
    t = p.read_text()
    reps = [
    ("./check.sh --remote                           # this repo's land_remote: the whole suite on GitHub Actions, the validates here; 75 if it couldn't run",
     "./check.sh --remote                           # this repo's land_remote, a direct landing's gate: the whole suite on GitHub Actions, the validates here; 75 if it couldn't run"),
    ("""land_rest`, so no landing stands on a round's gate: each runs the whole suite, `./check.sh
    --remote`, its `[commands] land_remote` (572), off this machine, and `./check.sh` here only when
    that couldn't run.
    """,
    """land_rest`, so no landing stands on a round's gate. A direct landing runs the whole suite,
    `./check.sh --remote`, its `[commands] land_remote` (572), off this machine, and `./check.sh` here
    only when that couldn't run. A landing through a pull request runs the whole suite once, as CI's
    `linux` and `windows` on its pull request, its `[git] pr_checks`, and at the tip only the two
    validates no runner can run, its `[commands] pr_rest` (714).
    """),
    ("""Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
    validate`, and on Windows the tests marked `portable` (`uv run --group dev pytest -q -m portable`
    here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
    pushed after, or by hand on a branch you pushed:
    `gh workflow run check.yml --ref <branch>`.
    """,
    """Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
    validate`, and on Windows the tests marked `portable` (`uv run --group dev pytest -q -m portable`
    here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
    pushed after, or by hand on a branch you pushed:
    `gh workflow run check.yml --ref <branch>`. It skips its suite on a push to `main` that GitHub's
    merge of a tested pull request made with the same tree (714): its `scope` job asks
    `tests/ci_skip.py`, which says `skip=true` only when the pull request merged as that commit, its
    head is another commit with that tree, and every `[git] pr_checks` check passed there. Every other
    push runs it, a direct landing's, a publish's and one the lookup couldn't settle among them, and a
    pull request's own checks are never skipped.
    """),
    ]
    for a,b in reps:
        assert a in t, a[:40]
        t = t.replace(a,b)
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     .github/workflows/check.yml |  32 +++++-
     .sdlc/SDLC.md               |  31 +++---
     .sdlc/config.toml           |  27 +++--
     docs/CONTRIBUTING.md        |  17 ++-
     tests/test_base_ci.py       |   2 +
     tests/test_ci.py            | 246 ++++++++++++++++++++++++++++++++++++++++++++
     6 files changed, 326 insertions(+), 29 deletions(-)

### Call 23

Command:
    sed -n 556,600p docs/CONTRIBUTING.md | grep -n "tests/" ; git grep -n "failed_gate.py\b" -- '*.md' ':!.sdlc/work' | cut -c1-160
Exit: 0
Stages: 0 0
Output:
    43:| `tests/` | pytest; skills are tested as text, the script by loading it by path |
    docs/CONTRIBUTING.md:196:repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    docs/CONTRIBUTING.md:282:bisect_remote`, asks `tests/failed_gate.py` first, as `--failed` does: with ids it runs

### Call 24

Command:
    uv run --group dev ruff format tests/ci_skip.py tests/test_ci.py tests/test_base_ci.py && uv run --group dev ruff check tests/ci_skip.py tests/test_ci.py tests/test_base_ci.py && uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py 2>&1 | tail -3 && uv run --group dev pytest -q -m portable tests/test_ci.py 2>&1 | tail -2
Exit: 1
Stages: 1
Output:
    3 files left unchanged
    E501 Line too long (134 > 100)
       --> tests/test_ci.py:134:101
        |
    132 | CHECK_YML = WORKFLOWS / "check.yml"
    133 | CONFIG = ROOT / ".sdlc" / "config.toml"
    134 | ON_BASE = "github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch)"  # fmt: skip
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    135 | SUITE_IF = f"${{{{ !cancelled() && !({ON_BASE} && needs.scope.outputs.skip == 'true') }}}}"
    136 | SCOPE_PERMISSIONS = {"contents": "read", "pull-requests": "read", "checks": "read"}
        |

    Found 1 error.

### Call 25

Command:
    uv run --group dev ruff format tests/ci_skip.py tests/test_ci.py tests/test_base_ci.py && uv run --group dev ruff check tests/ci_skip.py tests/test_ci.py tests/test_base_ci.py && uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py 2>&1 | tail -3 && uv run --group dev pytest -q -m portable tests/test_ci.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    3 files left unchanged
    All checks passed!
    ..................................................                       [100%]
    50 passed in 2.03s
    ................                                                         [100%]
    16 passed in 0.05s

### Call 26

Command:
    sed -n 700,730p scripts/sdlc.py; uv run --quiet --script scripts/sdlc.py config | grep -n '"warnings"\|"pr_checks"\|"pr_rest"' ; cat plugins/factory/scripts/*.py | grep -n "READ_ONLY_CHECK\|def read_only\|_check_allowed" | head
Exit: 0
Stages: 0 0 0
Output:
            return _resolve_docs(root, cfg, set()), [], True
        warnings = _apply_config(cfg, data)
        if cfg["archive"]["target"] not in ARCHIVE_TARGETS:
            warnings.append(f"archive.target must be one of {'|'.join(ARCHIVE_TARGETS)}")
        if cfg["git"]["pr_checks"] and cfg["git"]["land"] != "pr":
            warnings.append('git.pr_checks is set with no [git] land = "pr": nothing reads it')
        if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:
            warnings.append("commands.close_cleanup_runs is on with no close_cleanup: nothing runs")
        if bool(cfg["cases"]["scope"]) != bool(cfg["cases"]["run"]):
            warnings.append(CASES_HALF)
        if why := backend_problem(cfg):
            warnings.append(why)
        docs = data.get("docs")
        cfg = _resolve_docs(root, cfg, set(docs) if isinstance(docs, dict) else set())
        return cfg, warnings + unit_problems(cfg), True

    25:    "pr_rest": "claude plugin validate --strict . && claude plugin validate --strict plugins/factory",
    239:    "pr_checks": [
    303:  "warnings": []
    23861:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 27

Command:
    grep -n "def _apply_config" -A45 scripts/sdlc.py | grep -n "warn\|append" | head -20; sed -n 23861,23900p plugins/factory/scripts/factory.py
Exit: 0
Output:
    3:746-    warnings for the rest: `load_config()`'s reading, and `_config_at()`'s."""
    4:747-    warnings = []
    7:750-            warnings.append(f"unknown section [{section}]")
    11:754-                warnings.append(f"unknown key {section}.{key}")
    14:757-                warnings += said
    24:767-                    warnings.append(f"{section}.{key} must be a list of exit codes from 2 to 125")
    30:773-                    warnings.append(f"{section}.{key} must be a list of {what}")
    38:781-                    warnings.append(f"{section}.{key} must be a whole number, {span}")
    43:786-                    warnings.append(f"git.push must be a list of {' and '.join(PUSH_POINTS)}")

### Call 28

Command:
    grep -n "def read_only_command" -A60 plugins/factory/scripts/factory.py | head -90
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    grep -rn "def read_only_command" plugins/ scripts/ | head; 
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2557:def read_only_command(text: str, checkout: Path) -> str | None:

### Call 30

Command:
    sed -n 2480,2640p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def checks_sha(folder: Path) -> str | None:
        """The sha256 of change `folder`'s `checks.md` bytes, or None when it has none: what the
        person's yes covered, as `train --begin` records it, and what the approver judged."""
        path = folder / "checks.md"
        return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


    def own_limit(check: dict) -> dict:
        """`{"timeout": <seconds>}` for a check, as `sdlc.py` gives it, whose own `Timeout:` line set
        its limit, else empty (529 R15): the repo's default is no part of a check, so moving it never
        makes an unchanged one read as edited."""
        return {"timeout": check["timeout"]} if check.get("timeout_set") else {}


    def limit_said(check: dict) -> str:
        """` (limit <n>s)` for a check that sets its own limit (`own_limit()`), else nothing."""
        return f" (limit {check['timeout']}s)" if check.get("timeout") else ""


    def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:

### Call 31

Command:
    grep -n "^READ_ONLY_PROGRAMS\|^READ_ONLY_GIT" -A6 plugins/factory/scripts/landing.py | head -30
Exit: 0
Stages: 0 0
Output:
    2470:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    2471-                                "false", "git"})  # fmt: skip
    2472:READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    2473:READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    2474-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    2475-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    2476-GREP_FOLLOWS = frozenset("RSO")
    2477-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    2478-# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    2479-# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a

### Call 32

Command:
    grep -rn "load_config(ROOT\|config.*ROOT.*warnings\|\"warnings\"\] == \[\]" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_acceptance.py:466:    assert _read(repo)["warnings"] == []
    tests/test_acceptance.py:503:        assert found["warnings"] == [], found
    tests/test_deprecations.py:328:    reg = sdlc.deprecations(ROOT, sdlc.load_config(ROOT)[0])
    tests/test_factory_seed.py:1738:    assert code == 0 and out["depends_on"] == ["009"] and out["warnings"] == [], out
    tests/test_next_up.py:196:    assert _next(root)["warnings"] == []

### Call 33

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 34

Command:
    uv run --quiet --script scripts/sdlc.py accept 714 2>&1 | tail -20; git status --short
Exit: 0
Output:
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "fdb960b3425b5bf81845a3860864148acb123d75",
      "problems": [],
      "warnings": []
    }
     M .github/workflows/check.yml
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M docs/CONTRIBUTING.md
     M tests/test_base_ci.py
     M tests/test_ci.py
    ?? .sdlc/work/
    ?? tests/ci_skip.py

### Call 35

Command:
    uv run --quiet --script scripts/sdlc.py accept 714 2>&1 | grep -E '"name"|"passed"'; uv run --group dev python -c "
    import importlib.util, sys
    from pathlib import Path
    sys.path.insert(0,'plugins/factory/scripts')
    " ; grep -n "def cmd_precheck\|read_only_command(" plugins/factory/scripts/*.py | head -5
Exit: 0
Stages: 0 0
Output:
          "name": "The base names the pull-request gate",
          "passed": true,
          "name": "The skip decision gets the deep review",
          "passed": true,
          "name": "The docs name the pull-request gate",
          "passed": true,
      "passed": true,
    plugins/factory/scripts/autopilot.py:1049:    `read_only_command()` refuses, an open finding (378 R14), which no person has seen, an open
    plugins/factory/scripts/autopilot.py:1087:        if refused := factory.landing.read_only_command(check["command"], tree):
    plugins/factory/scripts/factory.py:5721:    """Each of change `folder`'s acceptance checks `landing.read_only_command()` refuses, as the
    plugins/factory/scripts/factory.py:5735:        if why := landing.read_only_command(command, root):
    plugins/factory/scripts/factory.py:11117:    checks' read-only list (`landing.read_only_command()`), or `sed -n` printing lines by number

### Call 36

Command:
    uv run --group dev python - <<'EOF'
    import importlib.util, json, subprocess
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec); spec.loader.exec_module(f)
    out = json.loads(subprocess.run(["uv","run","--quiet","--script","scripts/sdlc.py","accept","714"],capture_output=True,text=True).stdout)
    for c in out["checks"]:
        print(c["name"], "->", f.landing.read_only_command(c["command"], Path.cwd()))
    EOF
Exit: 0
Output:
    The base names the pull-request gate -> None
    The skip decision gets the deep review -> None
    The docs name the pull-request gate -> None

### Call 37

Command:
    grep -n "def test_off_the_base_push_nothing_is_read" -A10 tests/test_ci.py; grep -n "def test_a_failed_lookup_runs_the_suite" -A35 tests/test_ci.py
Exit: 0
Output:
    348-
    349-    for run in (gh(1, "[]"), gh(0, "not json"), gh(0, '{"message": "Not Found"}')):
    350-        monkeypatch.setattr(ci_skip.subprocess, "run", run)
    351-        assert _main(tmp_path, ci_skip.gh_read) == (0, "skip=false\n")
    352-    missing = GitHub(trees={PUSHED: TREE, HEAD: TREE})
    353-    missing.checks = [{"name": "linux"}, {"name": "windows"}]
    354-    cases = [
    355-        (raises, CONFIGURED),
    356-        (GitHub(pulls=[{"number": 7}]), CONFIGURED),
    357-        (GitHub(pulls={"message": "Not Found"}), CONFIGURED),
    358-        (missing, CONFIGURED),
    359-        (GitHub(), "[git\npr_checks = ["),
    360-    ]
    361-    for read, config in cases:
    362-        assert _main(tmp_path, read, config) == (0, "skip=false\n"), read
    363-
    364-
    365-def test_the_scope_step_writes_one_output_line(tmp_path: Path, capsys) -> None:
    366-    """714 R8: one `skip=` line to `GITHUB_OUTPUT`, and one line saying why: the pull request,
    367-    the shared tree and the checks on a skip, else the first condition that failed."""

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_ci.py")
    t = p.read_text()
    old = '''    skip, why = _decide(read, event=event, ref=ref, config="not toml [")
        assert skip is False and why
    '''
    new = '''    skip, why = _decide(read, event=event, ref=ref)
        assert skip is False and why
    '''
    assert old in t; t = t.replace(old, new)
    old = '''    def gh(code: int, out: str):
            def run(argv, **kw):
                assert argv[:2] == ["gh", "api"] and kw.get("encoding") == "utf-8"
                return subprocess.CompletedProcess(argv, code, out, "boom")

            return run

        def raises(path: str):
            raise RuntimeError("down")

        for run in (gh(1, "[]"), gh(0, "not json"), gh(0, '{"message": "Not Found"}')):
            monkeypatch.setattr(ci_skip.subprocess, "run", run)
            assert _main(tmp_path, ci_skip.gh_read) == (0, "skip=false\\n")
    '''
    new = '''    def gh(code: int, out: str | None = None):
            """A `gh` that answers each path as a tested merge would, or prints `out`, exiting
            `code`."""

            def run(argv, **kw):
                assert argv[:2] == ["gh", "api"] and kw.get("encoding") == "utf-8"
                said = json.dumps(GitHub()(argv[2])) if out is None else out
                return subprocess.CompletedProcess(argv, code, said, "boom")

            return run

        def raises(path: str):
            raise RuntimeError("down")

        monkeypatch.setattr(ci_skip.subprocess, "run", gh(0))
        assert _main(tmp_path, ci_skip.gh_read) == (0, "skip=true\\n"), "gh's answers are read"
        for run in (gh(1), gh(0, "not json"), gh(0, '{"message": "Not Found"}')):
            monkeypatch.setattr(ci_skip.subprocess, "run", run)
            assert _main(tmp_path, ci_skip.gh_read) == (0, "skip=false\\n")
    '''
    assert old in t; t = t.replace(old, new)
    old = "import re\nfrom pathlib import Path\n"
    assert old in t; t = t.replace(old, "import json\nimport re\nfrom pathlib import Path\n")
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_ci.py && uv run --group dev ruff check tests/test_ci.py && uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1 file left unchanged
    All checks passed!
    ................                                                         [100%]
    16 passed in 0.06s
    [This command modified 1 file you've previously read: tests/test_ci.py. Call Read before editing.]

### Call 39

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_pr_checks_name_the_suite_jobs 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['linux'] == ['linux', 'windows']
    E
    E         Right contains one more item: 'windows'
    E         Use -v to get more diff

### Call 40

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_pr_checks_name_the_suite_jobs 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['linux', 'windows'] == ['linux']
    E
    E         Left contains one more item: 'windows'

### Call 41

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_the_scope_job_reads_and_never_fails_the_run 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'continue-on-error'
    1 failed in 0.03s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_ci.py")
    t = p.read_text()
    reps = [
     ('    assert scope["if"] == ON_BASE\n    assert scope["continue-on-error"] is True\n    assert scope["permissions"] == SCOPE_PERMISSIONS\n',
      '    assert scope.get("if") == ON_BASE\n    assert scope.get("continue-on-error") is True\n    assert scope.get("permissions") == SCOPE_PERMISSIONS\n'),
     ('    assert first["with"]["persist-credentials"] is False\n',
      '    assert first.get("with", {}).get("persist-credentials") is False\n'),
     ('    assert {"DEFAULT_BRANCH", "GH_TOKEN"} <= set(decide["env"])\n',
      '    assert {"DEFAULT_BRANCH", "GH_TOKEN"} <= set(decide.get("env", {}))\n'),
     ('    assert job.pop("needs") == "scope"\n    assert job.pop("if") == SUITE_IF\n',
      '    assert job.pop("needs", None) == "scope"\n    assert job.pop("if", None) == SUITE_IF\n'),
    ]
    for a,b in reps:
        assert a in t, a
        t = t.replace(a,b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_ci.py::test_the_scope_job_reads_and_never_fails_the_run 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert None is True
    E        +  where None = <built-in method get of dict object at 0x106ceacc0>('continue-on-error')
    E        +    where <built-in method get of dict object at 0x106ceacc0> = {'if': "github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch)"...nts': 'read', 'pull-requests': 'read', 'check

### Call 43

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_a_suite_job_skips_only_on_a_matched_push_to_the_base tests/test_ci.py::test_the_scope_job_reads_and_never_fails_the_run 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert "${{ !(github...== 'true') }}" == "${{ !cancell...== 'true') }}"
    E
    E         - ${{ !cancelled() && !(github.event_name == 'push' && github.ref == format('refs/heads/{0}', github.event.repository.default_branch) && needs.scope.outputs.skip == 'true') }}
    E         ?    ----------------

### Call 44

Command:
    uv run --group dev pytest -q tests/test_ci.py 2>&1 | tail -1; grep -n "    tree = _tree\|    if _tree(read, repo, head) != tree:" tests/ci_skip.py
Exit: 0
Output:
    16 passed in 0.05s
    81:    tree = _tree(read, repo, sha)
    82:    if _tree(read, repo, head) != tree:

### Call 45

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_decide_skips_only_a_tested_merge 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
                "a check failed": dict(read=GitHub(checks=[_check("linux"), _check("windows", "failure")])),
                "a failed run beside a passed": dict(
    E           AssertionError: another tree

### Call 46

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_decide_skips_only_a_tested_merge 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
                "a check failed": dict(read=GitHub(checks=[_check("linux"), _check("windows", "failure")])),
                "a failed run beside a passed": dict(
    E           AssertionError: a check skipped

### Call 47

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_decide_skips_only_a_tested_merge 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
                "a check failed": dict(read=GitHub(checks=[_check("linux"), _check("windows", "failure")])),
                "a failed run beside a passed": dict(
    E       AssertionError: unexpected read: repos/o/r/commits/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/check-runs?filter=latest&per_page=100

### Call 48

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_decide_skips_only_a_tested_merge 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
                "a check failed": dict(read=GitHub(checks=[_check("linux"), _check("windows", "failure")])),
                "a failed run beside a passed": dict(
    E           AssertionError: a direct landing

### Call 49

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_off_the_base_push_nothing_is_read 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: read repos/o/r/commits/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/pulls
    E       AssertionError: read repos/o/r/commits/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/pulls
    E       AssertionError: read repos/o/r/commits/aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa/pulls

### Call 50

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_a_failed_lookup_runs_the_suite 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    _____________________ test_a_failed_lookup_runs_the_suite ______________________
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-5432/test_a_failed_lookup_runs_the_0')
        def test_a_failed_lookup_runs_the_suite(tmp_path: Path, monkeypatch) -> None:

### Call 51

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_a_failed_lookup_runs_the_suite 2>&1 | grep -E "^E " | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: assert (0, 'skip=true\n') == (0, 'skip=false\n')
    E
    E             At index 1 diff: 'skip=true\n' != 'skip=false\n'
    E             Use -v to get more diff

### Call 52

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_a_failed_lookup_runs_the_suite 2>&1 | grep -E "^E " | head -2
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: assert (0, 'skip=true\n') == (0, 'skip=false\n')
    E

### Call 53

Command:
    uv run --group dev pytest -q tests/test_ci.py::test_the_scope_step_writes_one_output_line 2>&1 | grep -E "^E " | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['skip=true: it was merged as aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, its head bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb shares tree cccccccccccccccccccccccccccccccccccccccc, and linux, windows passed there']
    E       assert (1 == 1 and '#7' in 'skip=true: it was merged as aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa, its head bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb shares tree cccccccccccccccccccccccccccccccccccccccc, and linux, windows passed ther

### Call 54

Command:
    uv run --group dev pytest -q tests/test_base_ci.py -k classifies 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'red' == 'green'
    E
    E         - green

### Call 55

Command:
    git status --short && git diff --stat scripts/ && uv run --group dev ruff format --check tests/ci_skip.py tests/test_ci.py tests/test_base_ci.py && uv run --group dev ruff check tests/ci_skip.py tests/test_ci.py tests/test_base_ci.py && uv run --group dev pytest -q tests/test_ci.py tests/test_base_ci.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
     M .github/workflows/check.yml
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M docs/CONTRIBUTING.md
     M tests/test_base_ci.py
     M tests/test_ci.py
    ?? .sdlc/work/
    ?? tests/ci_skip.py
    3 files already formatted
    All checks passed!
    50 passed in 1.96s

### Call 56

Command:
    env -i PATH="$PATH" python3 tests/ci_skip.py; echo "exit $?"; out=$(mktemp); env -i PATH="$PATH" GITHUB_EVENT_NAME=push GITHUB_REF=refs/heads/714-x GITHUB_SHA=abc GITHUB_REPOSITORY=o/r DEFAULT_BRANCH=main GITHUB_OUTPUT="$out" python3 tests/ci_skip.py; echo "exit $?"; cat "$out"; rm -f "$out"
Exit: 0
Output:
    skip=false: the lookup failed, so the suite runs: KeyError: 'GITHUB_SHA'
    exit 0
    skip=false: not a push to the base branch (push refs/heads/714-x)
    exit 0
    skip=false

### Call 57

Command:
    git grep -n "check\.yml\|\`linux\`\|pr_rest\b" -- README.md docs/ AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md plugins/factory/README.md | grep -v "^docs/REFERENCE.md.*pr_rest" | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
    .sdlc/SDLC.md:80:by CI's `linux` and `windows` on its pull request, the `[git] pr_checks` that `main`'s ruleset
    .sdlc/SDLC.md:81:requires, and by the two validates at the tip, the `pr_rest`, with no run on the mirror (714). A
    AGENTS.md:469:  that must pass on Windows is marked `portable`: CI's Windows job (`.github/workflows/check.yml`)
    docs/CONTRIBUTING.md:159:`linux` and `windows` on its pull request, its `[git] pr_checks`, and at the tip only the two
    docs/CONTRIBUTING.md:160:validates no runner can run, its `[commands] pr_rest` (714).
    docs/CONTRIBUTING.md:226:Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
    docs/CONTRIBUTING.md:230:`gh workflow run check.yml --ref <branch>`. It skips its suite on a push to `main` that GitHub's
    docs/CONTRIBUTING.md:322:reviewers' own commands, acceptance checks and ship by hand. CI's `check.yml` is unchanged.
    plugins/factory/README.md:281:  pull request are the landing's gate: the tip runs the leak scan and `[commands] pr_rest` in
    plugins/factory/README.md:282:  `check`'s place (`Scope: pr_rest`, bisected by itself), never `check`, a reuse or `land_remote`;

### Call 58

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 714 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 4.525 tests/test_next_up.py
    remote-gate-time 1.101 tests/test_nothing_local.py
    remote-gate-time 21.783 tests/test_patch_round.py
    remote-gate-time 46.114 tests/test_pr_reading.py
    remote-gate-time 1.914 tests/test_prompts.py
    remote-gate-time 130.921 tests/test_pull_request.py
    remote-gate-time 2.242 tests/test_readiness.py
    remote-gate-time 6.819 tests/test_registry.py
    remote-gate-time 13.285 tests/test_release.py
    remote-gate-time 4.759 tests/test_release_units.py
    remote-gate-time 0.375 tests/test_risk.py
    remote-gate-time 0.298 tests/test_session_temp.py
    remote-gate-time 1.597 tests/test_short_questions.py
    remote-gate-time 3.571 tests/test_status.py
    remote-gate-time 20.288 tests/test_surface.py
    remote-gate-time 4.368 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing - assert ['docs/CONTRI...r acceptance'] == []
    Remote gate red (red at gate (2): pytest): run 52732575276

### Call 59

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_no_doc_uses_a_retired_phrasing 2>&1 | grep -E "^E " | head -8; grep -n "def test_no_doc_uses_a_retired_phrasing" -B30 tests/test_feature_map.py | grep -n "RETIRED\|acceptance" | head
Exit: 0
Stages: 0 0 0
Output:
    E       assert ['docs/CONTRI...r acceptance'] == []
    E
    E         Left contains one more item: "docs/CONTRIBUTING.md:235: 'own checks', write acceptance checks, or acceptance"
    E         Use -v to get more diff
    3:279-            for pattern, instead in RETIRED_PHRASINGS:
    20:296-            for pattern in RETIRED_NAMES:

### Call 60

Command:
    sed -n 230,236p docs/CONTRIBUTING.md
Exit: 0
Output:
    `gh workflow run check.yml --ref <branch>`. It skips its suite on a push to `main` that GitHub's
    merge of a tested pull request made with the same tree (714): its `scope` job asks
    `tests/ci_skip.py`, which says `skip=true` only when the pull request merged as that commit, its
    head is another commit with that tree, and every `[git] pr_checks` check passed there. Every other
    push runs it, a direct landing's, a publish's and one the lookup couldn't settle among them, and a
    pull request's own checks are never skipped.

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md")
    t = p.read_text()
    old = """push runs it, a direct landing's, a publish's and one the lookup couldn't settle among them, and a
    pull request's own checks are never skipped.
    """
    new = """push runs it, a direct landing's, a publish's and one the lookup couldn't settle among them, and
    the push of a pull request's branch is never skipped.
    """
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -1; uv run --quiet --script scripts/sdlc.py accept 714 2>&1 | grep -E '^  "passed"'
Exit: 0
Stages: 0 0
Output:
    15 passed in 1.76s
      "passed": true,

### Call 62

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 714 2>&1 | grep -v "^remote-gate-time" | tail -15
Exit: 0
Stages: 0 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/714-pr-landings-run-the-suite-once/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 63

Command:
    ls .sdlc/work/714-pr-landings-run-the-suite-once/ .sdlc/work/714-pr-landings-run-the-suite-once/build 2>/dev/null; git status --short
Exit: 0
Output:
    .sdlc/work/714-pr-landings-run-the-suite-once/:
    checks.md
    intent.md
    plan.md
    runs
    spec.md
     M .github/workflows/check.yml
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     M docs/CONTRIBUTING.md
     M tests/test_base_ci.py
     M tests/test_ci.py
    ?? .sdlc/work/
    ?? tests/ci_skip.py

### Call 64

Command:
    sed -n 55,95p tests/ci_skip.py && git diff --stat && wc -l tests/ci_skip.py
Exit: 0
Output:
        found = read(f"repos/{repo}/commits/{head}/check-runs?filter=latest&per_page=100")
        runs = found["check_runs"]
        for name in names:
            own = [r for r in runs if r["name"] == name and r["app"]["slug"] == APP]
            if not own:
                return False, f"no {name} check ran on #{pull['number']}'s head {head}"
            if any(r["status"] != "completed" or r["conclusion"] != "success" for r in own):
                return False, f"{name} did not pass on #{pull['number']}'s head {head}"
        return True, (
            f"#{pull['number']} was merged as {sha}, its head {head} shares tree {tree}, "
            f"and {', '.join(names)} passed there"
        )
     .github/workflows/check.yml |  32 +++++-
     .sdlc/SDLC.md               |  31 +++---
     .sdlc/config.toml           |  27 +++--
     docs/CONTRIBUTING.md        |  17 ++-
     tests/test_base_ci.py       |   2 +
     tests/test_ci.py            | 260 +++++++++++++++++++++++++++++++++++++++++++-
     6 files changed, 339 insertions(+), 30 deletions(-)
         129 tests/ci_skip.py

