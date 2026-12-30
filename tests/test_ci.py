"""CI's own supply chain (221): every action a workflow runs is pinned to a commit, never to a tag
or branch, which its owner can move to other code that would then run with this repo's token. And
CI's suite runs once for a pull-request landing (714): `check.yml`'s jobs, the `[git] pr_checks`
that name them, and `tests/ci_skip.py`'s decision to skip the suite on a tested merge to `main`."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

pytestmark = pytest.mark.portable

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"
USES = re.compile(r"^\s*(?:-\s*)?uses:\s*(\S+)(.*)$")
QUOTED = re.compile(r"^([\"'])(.*)\1$")
PINNED = re.compile(r"^[\w.-]+/[\w./-]+@[0-9a-f]{40}$")
VERSION = re.compile(r"^\s+#\s*v\d+(\.\d+)*\s*$")


def workflow_files(folder: Path) -> list[Path]:
    """Every workflow GitHub runs from `folder`: it reads both `.yml` and `.yaml`."""
    return sorted(p for p in folder.iterdir() if p.suffix in (".yml", ".yaml"))


def unpinned(text: str) -> list[str]:
    """Each `uses:` line in a workflow's `text` that names no full commit SHA, or no trailing
    `# v<version>` comment saying which release that commit is. A value in one matching pair of
    `"` or `'` is read as its unquoted text, as YAML reads it. The comment must be `# v<digits>`,
    the form Dependabot keeps it in when it bumps the pin: a looser one would be left as it was,
    and drift from the SHA. A local action (`./...`) runs the repo's own code, so it is never
    one."""
    found = []
    for line in text.splitlines():
        match = USES.match(line)
        if not match:
            continue
        quoted = QUOTED.match(match.group(1))
        value = quoted.group(2) if quoted else match.group(1)
        if value.startswith("./"):
            continue
        if not PINNED.match(value) or not VERSION.match(match.group(2)):
            found.append(line.strip())
    return found


def split_pins(texts: dict[str, str]) -> dict[str, set[str]]:
    """Each action the workflows in `texts` (name to text) pin to more than one commit, with every
    pin as `<sha> (<workflow>)`. `gate.yml` pins each action to the commit `check.yml` does, so a
    bump that reaches one file and not the other shows here. A local action is never one."""
    pins: dict[str, set[str]] = {}
    for name, text in texts.items():
        for line in text.splitlines():
            match = USES.match(line)
            if not match:
                continue
            quoted = QUOTED.match(match.group(1))
            value = quoted.group(2) if quoted else match.group(1)
            if value.startswith("./") or "@" not in value:
                continue
            action, sha = value.rsplit("@", 1)
            pins.setdefault(action, set()).add(f"{sha} ({name})")
    return {
        action: found
        for action, found in pins.items()
        if len({pin.split(" ", 1)[0] for pin in found}) > 1
    }


def test_the_check_refuses_a_tag_or_branch_pin() -> None:
    sha = "11d5960a326750d5838078e36cf38b85af677262"
    text = (
        "steps:\n"
        "  - uses: actions/checkout@v4\n"
        "  - uses: actions/checkout@main\n"
        "  - uses: actions/checkout@11d5960\n"
        f"  - uses: actions/checkout@{sha}\n"
        f"  - uses: actions/checkout@{sha} # v4.4.0\n"
        f'  - uses: "actions/checkout@{sha}" # v4.4.0\n'
        f"  - uses: 'actions/checkout@{sha}' # v4.4.0\n"
        '  - uses: "actions/checkout@v4"\n'
        "  - uses: 'actions/checkout@main'\n"
        f"  - uses: \"actions/checkout@{sha}' # v4.4.0\n"
        "  - uses: ./.github/actions/local\n"
    )
    assert unpinned(text) == [
        "- uses: actions/checkout@v4",
        "- uses: actions/checkout@main",
        "- uses: actions/checkout@11d5960",
        f"- uses: actions/checkout@{sha}",
        '- uses: "actions/checkout@v4"',
        "- uses: 'actions/checkout@main'",
        f"- uses: \"actions/checkout@{sha}' # v4.4.0",
    ]


def test_a_yaml_workflow_is_read_as_well(tmp_path: Path) -> None:
    for name in ("a.yml", "b.yaml", "notes.md"):
        (tmp_path / name).write_text("", encoding="utf-8", newline="\n")
    assert [p.name for p in workflow_files(tmp_path)] == ["a.yml", "b.yaml"]


def test_every_action_is_pinned_to_a_commit() -> None:
    workflows = workflow_files(WORKFLOWS)
    assert workflows
    found = {p.name: unpinned(p.read_text(encoding="utf-8")) for p in workflows}
    assert all(not lines for lines in found.values()), found


def test_two_pins_of_one_action_are_refused() -> None:
    old, new = "1" * 40, "2" * 40
    texts = {
        "check.yml": f"  - uses: actions/checkout@{new} # v7.0.1\n"
        f"  - uses: astral-sh/setup-uv@{old} # v10.4.2\n",
        "gate.yml": f"  - uses: actions/checkout@{old} # v4.4.0\n"
        f"  - uses: astral-sh/setup-uv@{old} # v10.4.2\n"
        "  - uses: ./.github/actions/local\n",
    }
    assert split_pins(texts) == {"actions/checkout": {f"{new} (check.yml)", f"{old} (gate.yml)"}}


def test_each_action_is_pinned_to_one_commit_across_the_workflows() -> None:
    texts = {p.name: p.read_text(encoding="utf-8") for p in workflow_files(WORKFLOWS)}
    assert split_pins(texts) == {}


# ---------------------------------------------------------------- 714: the suite runs once


CHECK_YML = WORKFLOWS / "check.yml"
CONFIG = ROOT / ".sdlc" / "config.toml"
ON_BASE = (
    "github.event_name == 'push' && "
    "github.ref == format('refs/heads/{0}', github.event.repository.default_branch)"
)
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
    assert scope.get("if") == ON_BASE
    assert scope.get("continue-on-error") is True
    assert scope.get("permissions") == SCOPE_PERMISSIONS
    checkout = flow["jobs"]["linux"]["steps"][0]["uses"]
    assert checkout.startswith("actions/checkout@")
    first = scope["steps"][0]
    assert first["uses"] == checkout
    assert first.get("with", {}).get("persist-credentials") is False
    runs = [step["run"] for step in scope["steps"] if "run" in step]
    assert runs == ["python3 tests/ci_skip.py"]
    decide = next(step for step in scope["steps"] if "run" in step)
    assert {"DEFAULT_BRANCH", "GH_TOKEN"} <= set(decide.get("env", {}))
    assert scope["outputs"]["skip"] == f"${{{{ steps.{decide['id']}.outputs.skip }}}}"
    assert not any("${{" in run for run in runs)
    assert "secrets." not in yaml.safe_dump(scope)


@pytest.mark.parametrize("name", ["linux", "windows"])
def test_a_suite_job_skips_only_on_a_matched_push_to_the_base(name: str) -> None:
    """714 R4: a suite job waits for `scope` and skips only on a push to the base branch that
    `scope` positively matched; nothing else in it reads `scope`."""
    import yaml

    job = dict(_workflow()["jobs"][name])
    assert job.pop("needs", None) == "scope"
    assert job.pop("if", None) == SUITE_IF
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
        if path.endswith("/check-runs?filter=latest&per_page=100"):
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
            read=GitHub(pulls=[_pull(head={"sha": PUSHED, "ref": "x"})], trees={PUSHED: TREE})
        ),  # fmt: skip
        "another tree": dict(read=GitHub(trees={PUSHED: TREE, HEAD: "e" * 40})),
        "a check missing": dict(read=GitHub(checks=[_check("linux")])),
        "a check skipped": dict(
            read=GitHub(checks=[_check("linux"), _check("windows", "skipped")])
        ),
        "a check neutral": dict(
            read=GitHub(checks=[_check("linux"), _check("windows", "neutral")])
        ),
        "a check pending": dict(
            read=GitHub(checks=[_check("linux"), _check("windows", None, "in_progress")])
        ),
        "a check failed": dict(read=GitHub(checks=[_check("linux"), _check("windows", "failure")])),
        "a check by another app": dict(
            read=GitHub(checks=[_check("linux"), _check("windows", app="someone")])
        ),
        "a failed run beside a passed": dict(
            read=GitHub(checks=[_check("linux"), _check("windows"), _check("windows", "failure")])
        ),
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

    skip, why = _decide(read, event=event, ref=ref)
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

    def gh(code: int, out: str | None = None):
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
    assert _main(tmp_path, ci_skip.gh_read) == (0, "skip=true\n"), "gh's answers are read"
    for run in (gh(1), gh(0, "not json"), gh(0, '{"message": "Not Found"}')):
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
