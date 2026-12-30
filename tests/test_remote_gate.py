"""565: the round gate run on GitHub Actions on the private gate mirror (`tests/remote_gate.py`).

Every test is offline. The mirror is a local bare repo the scratch checkout reaches through git's
own `url.<base>.insteadOf`, with a `pre-receive` hook that logs each ref pushed to it (and refuses
as many creates as a test asks), and `gh` is a stand-in on `PATH` that answers from a plan file and
logs its arguments. What the mirror received is read from the bare repo itself, so no expected
value comes from the helper's own code.
"""

from __future__ import annotations

import importlib.util
import json
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import time
import traceback
from pathlib import Path
from types import SimpleNamespace

import fake_gh
import impact_gate
import pytest
import remote_gate
import round_gate
import yaml

ROOT = Path(__file__).resolve().parents[1]
GATE_YML = ROOT / ".github" / "workflows" / "gate.yml"
MIRROR = "gate-owner/gate-mirror"
URL = f"https://github.com/{MIRROR}.git"
LOGIN = "tester"
RUN = 4242
ZERO = "0" * 40


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# The stand-in `gh`: logs its arguments, one JSON list a line, then answers from the plan file
# `GH_PLAN` by the kind of call, the nth answer for its nth call and the last one after, with
# `{id}` replaced by the gate id the dispatch was given. One function, `stub()`, run as a script
# by the shim on `PATH` and called in this process by `_gate_gh()` (669).
GH_STUB = r"""
import os, sys, time
# Bound once, at load: a test may stand in for `json.dumps` in its own process, where the
# stub runs too (`test_a_failed_impact_carry_leaves_the_tree_as_added`).
from json import dumps, loads
from pathlib import Path


def stub(args, env, hang):
    log = Path(env["GH_LOG"])
    with log.open("a", encoding="utf-8", newline="\n") as f:
        f.write(dumps(args) + "\n")
    with Path(env["GH_LOG"] + ".host").open("a", encoding="utf-8", newline="\n") as f:
        f.write(env.get("GH_HOST", "") + "\n")
    if args[:2] == ["api", "user"]:
        key = "login"
    elif args[:1] == ["api"] and "/settings/billing/budgets" in args[1]:
        key = "budgets"
    elif args[:1] == ["api"] and "/settings/billing/usage" in args[1]:
        key = "usage"
    elif args[:1] == ["api"] and "/contents/" not in args[1]:
        key = "private"
    elif args[:1] == ["api"]:
        key = "contents"
    elif args[:2] == ["workflow", "run"]:
        key = "dispatch"
    elif args[:2] == ["run", "list"]:
        key = "list"
    elif args[:2] == ["run", "view"]:
        key = "logs" if "--log-failed" in args else "times" if "--log" in args else "view"
    elif args[:2] == ["run", "cancel"]:
        key = "cancel"
    else:
        key = "other"
    plan = loads(Path(env["GH_PLAN"]).read_text(encoding="utf-8"))
    answers = plan.get(key) or [{}]
    count = Path(env["GH_PLAN"] + "." + key)
    n = int(count.read_text(encoding="utf-8")) if count.exists() else 0
    count.write_text(str(n + 1), encoding="utf-8", newline="\n")
    answer = answers[min(n, len(answers) - 1)]
    ident = ""
    for line in log.read_text(encoding="utf-8").splitlines():
        for arg in loads(line):
            if arg.startswith("id="):
                ident = arg[3:]
    out = answer.get("out", "")
    out = out if isinstance(out, str) else dumps(out)
    if answer.get("sleep", 0) > 0:
        hang(answer["sleep"])
    err = answer.get("err", "")
    return answer.get("code", 0), out.replace("{id}", ident), err.replace("{id}", ident)


if __name__ == "__main__":
    code, out, err = stub(sys.argv[1:], os.environ, time.sleep)
    sys.stdout.write(out)
    sys.stderr.write(err)
    sys.exit(code)
"""
# `stub()`, for the in-process side.
_STUB: dict = {"__name__": "gh_stub"}
exec(compile(GH_STUB, "gh_stub.py", "exec"), _STUB)


def _gate_gh(w: SimpleNamespace, real):
    """A `Gate.gh` that runs `stub()` in this process, under the call's own environment, where
    `PATH` there finds the world's shim, and calls `real` wherever else it would reach. A plan
    answer that sleeps is refused, as `fake_gh` refuses a wait, and fails the test."""
    shim = os.path.normcase(os.path.abspath(w.tmp / "bin" / "gh"))

    def refuse(seconds: float) -> None:
        fake_gh.refuse("sleep", seconds)

    def gh(self, *args: str) -> subprocess.CompletedProcess:
        found = shutil.which("gh", path=self.env.get("PATH"))
        if not found or os.path.normcase(os.path.abspath(found)) != shim:
            return real(self, *args)
        try:
            code, out, err = _STUB["stub"](list(args), self.env, refuse)
        except fake_gh.Refused as e:
            code, out, err = 1, "", f"{e}\n"
        except Exception:
            # As the shim's process would crash: exit 1, its traceback on stderr.
            code, out, err = 1, "", traceback.format_exc()
        # As `_call`'s text mode reads a process's streams.
        text = [s.replace("\r\n", "\n").replace("\r", "\n") for s in (out, err)]
        return subprocess.CompletedProcess(["gh", *args], code, *text)

    return gh


GH_SHIM = '#!/bin/sh\nexec "$STUB_PYTHON" "$GH_STUB" "$@"\n'
# The mirror's hook: logs `<old> <new> <ref>` for each ref pushed, and refuses a push that
# creates or moves a ref while the count in `refuse` is above 0, counting it down. It always
# says the mirror's URL and name on stderr, as a host's hook might.
HOOK = """#!/bin/sh
refuse=$(cat "{refuse}" 2>/dev/null || echo 0)
status=0
while read old new ref; do
  printf '%s %s %s\\n' "$old" "$new" "$ref" >> "{log}"
  if [ "$new" != "{zero}" ] && [ "$refuse" -gt 0 ]; then status=1; fi
done
echo "hello from {url} ({mirror})" >&2
if [ "$status" = 1 ]; then
  echo $((refuse - 1)) > "{refuse}"
  echo "refused by {url}" >&2
  exit 1
fi
"""


def _git(cwd: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=True
    )
    return done.stdout


def _log_line(job: str, step: str, text: str) -> str:
    return f"{job}\t{step}\t2026-12-25T10:03:01.1234567Z {text}"


STEP_NAMES = [
    "Set up job",
    "Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
    "Run astral-sh/setup-uv@36300bab3f61b84e19f32b6bd26b7897f3c7e951",
    "Run git config --global user.name ci && git config --global user.email ci@example.com",
    "Run uv sync --group dev",
    "playwright install",
    "ruff check",
    "ruff format --check",
    "pytest",
    "Post Run actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1",
    "Complete job",
]


def _job(shard: int, failing: str | None = None, **fields) -> dict:
    """A job as `gh run view --json jobs` gives it, every step a success but `failing`, which
    fails, and the gate steps after it, which are skipped."""
    steps, after = [], False
    for number, name in enumerate(STEP_NAMES, 1):
        conclusion = "success"
        if name == failing:
            conclusion, after = "failure", True
        elif after and name in (*remote_gate.GATE_STEPS, "Run uv sync --group dev"):
            conclusion = "skipped"
        steps.append(
            {
                "completedAt": "2026-12-25T10:04:00Z",
                "conclusion": conclusion,
                "name": name,
                "number": number,
                "startedAt": "2026-12-25T10:00:10Z",
                "status": "completed",
            }
        )
    job = {
        "completedAt": "2026-12-25T10:04:30Z",
        "conclusion": "failure" if failing else "success",
        "databaseId": 900 + shard,
        "name": f"gate ({shard})",
        "startedAt": "2026-12-25T10:00:10Z",
        "status": "completed",
        "steps": steps,
        "url": f"https://github.com/{MIRROR}/actions/runs/{RUN}/job/{900 + shard}",
    }
    return job | fields


def _run(jobs: list[dict], status: str = "completed", conclusion: str | None = None) -> dict:
    if conclusion is None:
        failed = any(j["conclusion"] != "success" for j in jobs)
        conclusion = "failure" if failed else "success"
    return {
        "status": status,
        "conclusion": conclusion if status == "completed" else "",
        "jobs": jobs,
    }


PASSED_RUN = _run([_job(n) for n in (1, 2, 3, 4)])
RED_RUN = _run([_job(1), _job(2, "pytest"), _job(3), _job(4)])
GOING_RUN = _run(
    [_job(n, status="in_progress", conclusion="", steps=[]) for n in (1, 2, 3, 4)],
    status="in_progress",
)
QUEUED_RUN = _run(
    [_job(n, status="queued", conclusion="", steps=[], startedAt=None) for n in (1, 2, 3, 4)],
    status="queued",
)


@pytest.fixture
def fake_time(monkeypatch) -> SimpleNamespace:
    """The helper's clock and sleep stood in: a sleep moves the clock, at once."""
    t = SimpleNamespace(now=1000.0, slept=[])

    def sleep(seconds: float) -> None:
        t.slept.append(seconds)
        t.now += seconds

    monkeypatch.setattr(remote_gate, "clock", lambda: t.now)
    monkeypatch.setattr(remote_gate, "sleep", sleep)
    return t


@pytest.fixture
def world(tmp_path: Path, request, monkeypatch) -> SimpleNamespace:
    """A checkout with a commit, a staged edit, an unstaged one, an untracked file and an ignored
    one, `gate.mirror` set; a bare mirror with `main`, reached through `insteadOf`, its hook
    logging; an `origin` with a hook of its own; and the stand-in `gh` on `PATH`, answering as a
    passing run would, and answering `Gate.gh` in this process unless the test is marked
    `real_gh` (669)."""
    repo, bare, origin = (
        tmp_path / "repo",
        tmp_path / "gate-owner" / "gate-mirror.git",
        tmp_path / "origin.git",
    )
    stubs = tmp_path / "bin"
    for folder in (repo, bare.parent, stubs):
        folder.mkdir(parents=True)
    _git(repo, "init", "-q", "-b", "main")
    for key, value in (
        ("user.name", "t"),
        ("user.email", "t@example.com"),
        ("commit.gpgsign", "false"),
    ):
        _git(repo, "config", key, value)
    (repo / ".github" / "workflows").mkdir(parents=True)
    (repo / ".github" / "workflows" / "gate.yml").write_text("name: gate\n", newline="\n")
    (repo / ".gitignore").write_text("ignored.txt\n", newline="\n")
    (repo / "tracked.txt").write_text("tracked\n", newline="\n")
    (repo / "staged.txt").write_text("staged\n", newline="\n")
    _git(repo, "add", "-A")
    _git(repo, "commit", "-q", "-m", "first")
    for path in (bare, origin):
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(path))
        _git(repo, "push", "-q", str(path), "main")
    (repo / "staged.txt").write_text("staged, edited\n", newline="\n")
    _git(repo, "add", "staged.txt")
    (repo / "tracked.txt").write_text("tracked, edited\n", newline="\n")
    (repo / "new.txt").write_text("untracked\n", newline="\n")
    (repo / "ignored.txt").write_text("ignored\n", newline="\n")
    _git(repo, "remote", "add", "origin", str(origin))
    _git(repo, "config", KEY, MIRROR)
    _git(repo, "config", f"url.{bare.as_posix()}.insteadOf", URL)
    w = SimpleNamespace(
        repo=repo, bare=bare, origin=origin, tmp=tmp_path,
        hook_log=tmp_path / "hook.log", origin_log=tmp_path / "origin.log",
        refuse=tmp_path / "refuse", gh_log=tmp_path / "gh.log", plan=tmp_path / "plan.json",
    )  # fmt: skip
    for path, log in ((bare, w.hook_log), (origin, w.origin_log)):
        hook = path / "hooks" / "pre-receive"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text(
            HOOK.format(refuse=w.refuse, log=log, zero=ZERO, url=URL, mirror=MIRROR), newline="\n"
        )
        hook.chmod(0o755)
    (tmp_path / "gh_stub.py").write_text(GH_STUB, newline="\n")
    (stubs / "gh").write_text(GH_SHIM, newline="\n")
    (stubs / "gh").chmod(0o755)
    blob = _git(repo, "hash-object", ".github/workflows/gate.yml").strip()
    w.answers = {
        "login": [{"out": f"{LOGIN}\n"}],
        "private": [{"out": "true\n"}],
        "contents": [{"out": f"{blob}\n"}],
        "dispatch": [{}],
        "list": [{"out": [{"databaseId": RUN, "displayTitle": "gate {id}"}]}],
        "view": [{"out": PASSED_RUN}],
        "logs": [{"out": ""}],
        "times": [{"out": ""}],
        "cancel": [{}],
    }
    env = {k: v for k, v in os.environ.items() if k not in ("SDLC_CHANGED", "GH_TOKEN")}
    w.env = env | {
        "PATH": f"{stubs}{os.pathsep}{os.environ['PATH']}",
        "STUB_PYTHON": sys.executable,
        "GH_STUB": str(tmp_path / "gh_stub.py"),
        "GH_LOG": str(w.gh_log),
        "GH_PLAN": str(w.plan),
    }
    w.plan.write_text(json.dumps(w.answers), newline="\n")
    # 602: a fresh cache of a failed billing read, so a gate here reads no billing and warns of
    # nothing, as on a clone whose `gh` can't read it; the billing tests replace it.
    _billing_cache(w, None)
    if not request.node.get_closest_marker("real_gh"):
        fake_gh.REFUSALS.clear()
        monkeypatch.setattr(remote_gate.Gate, "gh", _gate_gh(w, remote_gate.Gate.gh))
        request.addfinalizer(lambda: fake_gh.check_refusals(request.node.nodeid))
    return w


KEY = remote_gate.KEY


def _billing_cache(w: SimpleNamespace, billing: dict | None, at=None, owner: str = "gate-owner",
                   month: str | None = None, rechecked: bool = False) -> Path:  # fmt: skip
    """`BILLING_FILE` in the checkout's git common dir, as a read at `at` (now) of `owner`'s
    billing in `month` (the month now) left it: `billing`'s figures, or None for a failed read;
    `rechecked` as a recheck of a warning left it (655)."""
    at = at or remote_gate.now()
    path = w.repo / ".git" / remote_gate.BILLING_FILE
    month = month or remote_gate.now().strftime("%Y-%m")
    body = {"owner": owner, "month": month, "at": at.isoformat(), "billing": billing,
            "rechecked": rechecked}  # fmt: skip
    path.write_text(json.dumps(body), encoding="utf-8")
    return path


def _plan(w: SimpleNamespace, **answers: list[dict]) -> None:
    """The stand-in `gh`'s answers: the passing run's, with `answers` in their place."""
    w.plan.write_text(json.dumps(w.answers | answers), newline="\n")


def _gate(w: SimpleNamespace, capsys, **env: str) -> tuple[int, str]:
    """`run` in the scratch checkout, in this process; its exit and all it printed."""
    code = remote_gate.run(w.repo, w.env | env)
    out = capsys.readouterr()
    return code, out.out + out.err


def _gh_calls(w: SimpleNamespace) -> list[list[str]]:
    if not w.gh_log.exists():
        return []
    return [json.loads(line) for line in w.gh_log.read_text(encoding="utf-8").splitlines()]


def _pushes(log: Path) -> list[tuple[str, str, str]]:
    if not log.exists():
        return []
    return [tuple(line.split(" ")) for line in log.read_text(encoding="utf-8").splitlines()]


def _snapshot(repo: Path) -> tuple:
    """What the checkout must still be after a run."""
    return (
        _git(repo, "status", "--porcelain=v1", "-uall"),
        (repo / ".git" / "index").read_bytes(),
        _git(repo, "rev-parse", "HEAD"),
        _git(repo, "for-each-ref"),
    )


# R3


@pytest.mark.portable
def test_a_mirror_is_owner_and_name() -> None:
    """R3: only `<owner>/<name>` names a mirror."""
    assert remote_gate.mirror_of(f"  {MIRROR}\n") == MIRROR
    for bad in ("", "\n", "gate-mirror", "a/b/c", "/name", "owner/", URL, "owner name/x"):
        assert remote_gate.mirror_of(bad) is None, bad


@pytest.mark.parametrize(
    "value", [None, "", "gate-mirror", "a/b/c"], ids=["unset", "empty", "bare", "deep"]
)
def test_no_mirror_falls_back_before_anything_runs(world, capsys, value) -> None:
    """R3: with no `gate.mirror` of the shape `<owner>/<name>`, `run` exits 75 with one line naming
    the key, having made no `gh` call and pushed nothing."""
    _git(world.repo, "config", "--unset", KEY)
    if value is not None:
        _git(world.repo, "config", KEY, value)
    code, out = _gate(world, capsys)
    assert code == 75, out
    assert len(out.splitlines()) == 1 and "no gate mirror is set" in out and KEY in out, out
    # 567 R12: the line names the gate to run here, and no longer says that it runs.
    assert "./check.sh --round" in out and "runs here instead" not in out, out
    assert _gh_calls(world) == []
    assert _pushes(world.hook_log) == [] and _pushes(world.origin_log) == []


@pytest.mark.parametrize(
    "answer",
    [{"out": "false\n"}, {"out": "\n"}, {"code": 1, "err": "gh: Not Found (HTTP 404)\n"}],
    ids=["public", "unknown", "unreadable"],
)
def test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed(
    world, capsys, fake_time, answer
) -> None:
    """Round 1 (security): the scratch commit carries the change's uncommitted folder, so a mirror
    GitHub doesn't say is private (a public one, an answer that isn't `true`, one that can't be
    read) gets nothing: `run` exits 75 saying so, with no ref pushed and nothing dispatched."""
    _plan(world, private=[answer])
    code, out = _gate(world, capsys)
    assert code == 75 and "not a private repo" in out, out
    assert _pushes(world.hook_log) == [] and _pushes(world.origin_log) == []
    asked = [c for c in _gh_calls(world) if c[:2] == ["api", f"repos/{MIRROR}"]]
    assert asked and asked[0][2:4] == ["--jq", ".private"], _gh_calls(world)
    assert not [c for c in _gh_calls(world) if c[:2] == ["workflow", "run"]]
    assert MIRROR not in out


# R4


@pytest.mark.parametrize("outcome", ["pass", "red", "fallback", "budget"])
def test_the_scratch_commit_is_the_worktree_and_moves_nothing(
    world, capsys, fake_time, outcome
) -> None:
    """R4: whatever the outcome, the checkout's status, index bytes, `HEAD` and refs are as they
    were; and the commit the mirror received holds the staged, unstaged and untracked edits, not
    the ignored file, on `HEAD` alone."""
    head = _git(world.repo, "rev-parse", "HEAD").strip()
    before = _snapshot(world.repo)
    answers = {
        "pass": {},
        "red": {"view": [{"out": RED_RUN}]},
        "fallback": {"dispatch": [{"code": 1, "err": "HTTP 422"}]},
        "budget": {"view": [{"out": GOING_RUN}]},
    }[outcome]
    _plan(world, **answers)
    code, out = _gate(world, capsys)
    assert code == {"pass": 0, "red": 1, "fallback": 75, "budget": 75}[outcome], out
    assert _snapshot(world.repo) == before
    [created] = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    commit = created[1]
    assert _git(world.bare, "rev-list", "--parents", "-n", "1", commit).split() == [commit, head]
    files = set(_git(world.bare, "ls-tree", "-r", "--name-only", commit).split())
    assert files == {
        ".github/workflows/gate.yml",
        ".gitignore",
        "tracked.txt",
        "staged.txt",
        "new.txt",
    }
    assert _git(world.bare, "show", f"{commit}:staged.txt") == "staged, edited\n"
    assert _git(world.bare, "show", f"{commit}:tracked.txt") == "tracked, edited\n"
    assert _git(world.bare, "show", f"{commit}:new.txt") == "untracked\n"


# R5


def test_only_a_gate_ref_is_pushed_and_it_is_removed(world, capsys, fake_time) -> None:
    """R5: the mirror sees one create and one delete of the same `refs/gates/<login>/` ref and
    ends with the refs it began with; `origin` sees nothing."""
    refs = _git(world.bare, "for-each-ref")
    code, out = _gate(world, capsys)
    assert code == 0, out
    pushes = _pushes(world.hook_log)
    assert len(pushes) == 2, pushes
    (old, new, ref), (old2, new2, ref2) = pushes
    assert old == ZERO and new != ZERO and old2 == new and new2 == ZERO
    assert ref == ref2 and ref.startswith(f"refs/gates/{LOGIN}/"), ref
    assert _git(world.bare, "for-each-ref") == refs
    assert _pushes(world.origin_log) == []


# R6


def test_a_refused_push_is_retried_once(world, capsys, fake_time) -> None:
    """R6: a push refused once goes through on its retry; one refused every time is tried twice,
    then 75, saying so, with nothing dispatched."""
    world.refuse.write_text("1\n", newline="\n")
    code, out = _gate(world, capsys)
    assert code == 0, out
    creates = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    assert len(creates) == 2 and creates[0] == creates[1], creates
    world.hook_log.unlink()
    world.gh_log.unlink()
    world.refuse.write_text("99\n", newline="\n")
    code, out = _gate(world, capsys)
    assert code == 75 and "refused" in out, out
    assert len(_pushes(world.hook_log)) == 2, "two attempts, and no delete of a ref never made"
    assert not [c for c in _gh_calls(world) if c[:2] == ["workflow", "run"]]


# R7


@pytest.mark.parametrize(
    ("answer", "says"),
    [
        ({"out": "0123456789abcdef0123456789abcdef01234567\n"}, "differs"),
        ({"code": 1, "err": "gh: Not Found (HTTP 404)\n"}, "has no"),
    ],
    ids=["differs", "missing"],
)
def test_a_stale_mirror_workflow_falls_back(world, capsys, fake_time, answer, says) -> None:
    """R7: a mirror whose `main` copy of `gate.yml` is missing or differs from the tree's gets
    nothing pushed, and `run` exits 75 saying which and naming the step that updates it."""
    _plan(world, contents=[answer])
    code, out = _gate(world, capsys)
    assert code == 75, out
    assert says in out and remote_gate.UPDATE_STEP in out, out
    assert _pushes(world.hook_log) == []
    contents = [c for c in _gh_calls(world) if c[0] == "api" and "/contents/" in c[1]]
    assert len(contents) == 1 and "ref=main" in contents[0][1], contents


# R8


def _factory():
    return _load("factory_for_remote_gate", ROOT / "plugins" / "factory" / "scripts" / "factory.py")


def test_the_runner_leaves_out_what_the_round_would(monkeypatch) -> None:
    """R8: for any `SDLC_CHANGED`, the inputs the dispatch passes give `shard` an `SDLC_CHANGED`
    under which `left_out()` names the same files as it does here, and `changed` holds trigger
    paths alone."""
    # A runner's checkout is the round's scratch commit, which may carry an impact map naming the
    # round's own paths (`carried()`); this asks of the inputs alone, so it reads none.
    monkeypatch.setattr(remote_gate, "carried", lambda root, env: None)
    every = sorted({p for paths in round_gate.TRIGGERS.values() for p in paths})
    most = _factory().CHANGED_MAX
    mix, size = [], 0
    for n in range(most):
        line = every[n % len(every)] if n % 7 == 0 else f"docs/file-{n:05}.md"
        if size + len(line) + 1 > most:
            break
        mix.append(line)
        size += len(line) + 1
    cases = [None, "", "README.md\ndocs/CONTRIBUTING.md", *every, "\n".join(mix)]
    for changed in cases:
        inputs = remote_gate.reduced_changed(changed)
        _, env = remote_gate.shard_command(
            1, 4, ROOT, {"CHANGED": inputs[0], "CHANGED_SET": inputs[1], "SDLC_CHANGED": "x"}
        )
        runner = env.get("SDLC_CHANGED")
        assert (runner is None) == (changed is None), changed
        assert round_gate.left_out(runner) == round_gate.left_out(changed), changed
        assert set(inputs[0].splitlines()) <= set(every), changed
    assert len(remote_gate.reduced_changed("\n".join(mix))[0]) < 1000


def test_the_dispatch_passes_the_four_inputs(world, capsys, fake_time) -> None:
    """R8: the dispatch names the scratch commit, the gate's id and the cut `changed`."""
    code, out = _gate(world, capsys, SDLC_CHANGED="README.md\nscripts/retro.py")
    assert code == 0, out
    [dispatch] = [c for c in _gh_calls(world) if c[:2] == ["workflow", "run"]]
    fields = dict(a.split("=", 1) for a in dispatch if "=" in a)
    [created] = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    assert fields["ref"] == created[1] and created[2].endswith("/" + fields["id"])
    assert fields["changed"] == "scripts/retro.py" and fields["changed_set"] == "true"
    assert dispatch[dispatch.index("--ref") : dispatch.index("--ref") + 2] == ["--ref", "main"]


# R9


@pytest.mark.portable
def test_every_test_file_is_in_exactly_one_shard() -> None:
    """R9: the four shards together hold every file pytest's default patterns match under
    `testpaths`, each once, whatever the round left out."""
    tests = ROOT / "tests"
    every = {
        p.relative_to(ROOT).as_posix()
        for p in (*tests.rglob("test_*.py"), *tests.rglob("*_test.py"))
    }
    for changed in (None, "README.md", "scripts/retro.py"):
        shards = [
            remote_gate.shard_command(
                i,
                4,
                ROOT,
                {"CHANGED": changed or "", "CHANGED_SET": "true" if changed else "false"},
            )[0]
            for i in (1, 2, 3, 4)
        ]
        flat = [path for shard in shards for path in shard]
        assert sorted(flat) == sorted(every), changed
        assert all(shards), "no shard is empty"


@pytest.mark.portable
def test_the_split_is_deterministic() -> None:
    """R9: the split is greedy by size, largest first, a left-out file weighing nothing, and the
    same for the same files in any order."""
    files = [("a", 10), ("b", 9), ("c", 8), ("d", 1)]
    assert remote_gate.split(files, 2, set()) == [["a", "d"], ["b", "c"]]
    assert remote_gate.split(files, 2, {"a"}) == [["a", "b"], ["c", "d"]]
    real = remote_gate.suite_files(ROOT)
    shuffled = real[:]
    random.Random(565).shuffle(shuffled)
    light = set(round_gate.left_out(""))
    assert remote_gate.split(shuffled, 4, light) == remote_gate.split(real, 4, light)


# 576: the split by measured time


@pytest.mark.portable
def test_measured_times_balance_what_size_gets_wrong() -> None:
    """576: with every file measured, the split deals by seconds, largest first: the two slow
    files size put together land apart."""
    files = [("a", 100), ("b", 90), ("c", 80), ("d", 10)]
    times = {"a": 1.0, "b": 50.0, "c": 50.0, "d": 2.0}
    assert remote_gate.split(files, 2, set()) == [["a", "d"], ["b", "c"]]
    assert remote_gate.split(files, 2, set(), times) == [["b", "d"], ["a", "c"]]
    assert remote_gate.split(files, 2, {"b"}, times) == [["c"], ["a", "b", "d"]]


@pytest.mark.portable
def test_no_times_is_todays_split() -> None:
    """576: no map, an empty one, or one naming none of the files splits by size exactly."""
    files = [("a", 10), ("b", 9), ("c", 8), ("d", 1)]
    for times in (None, {}, {"gone.py": 9.0}):
        assert remote_gate.split(files, 2, set(), times) == [["a", "d"], ["b", "c"]], times
        assert remote_gate.split(files, 2, {"a"}, times) == [["a", "b"], ["c", "d"]], times


@pytest.mark.portable
def test_an_unmeasured_file_weighs_its_scaled_size() -> None:
    """576: a file with no time weighs its size at the measured files' seconds per byte (here
    101 s over 20 bytes, so 30 bytes weigh 151.5 s, more than `a`'s 100 s), never its bytes."""
    files = [("a", 10), ("b", 10), ("c", 30)]
    times = {"a": 100.0, "b": 1.0}
    assert remote_gate.split(files, 2, set(), times) == [["c"], ["a", "b"]]


# 653: the browser tests ride shard 1, the one shard that installs Chromium

BROWSER_MARK = re.compile(r"^\s*(?:@pytest\.mark\.browser\b|pytestmark\b.*\bmark\.browser\b)", re.M)


@pytest.mark.portable
def test_every_browser_file_is_pinned() -> None:
    """653: every test file holding `pytest.mark.browser` is in `BROWSER_FILES`, so a browser
    test added elsewhere fails here rather than skipping on a shard with no Chromium."""
    marked = {
        path
        for path, _ in remote_gate.suite_files(ROOT)
        if BROWSER_MARK.search((ROOT / path).read_text(encoding="utf-8"))
    }
    assert marked, "the suite has browser tests"
    assert marked == set(remote_gate.BROWSER_FILES)


@pytest.mark.portable
def test_the_browser_file_rides_shard_one() -> None:
    """653: a `BROWSER_FILES` file lands on shard `BROWSER_SHARD` whatever its weight, the light
    set, the times or the order, and every file still lands once."""
    assert remote_gate.BROWSER_SHARD == 1
    [browser] = remote_gate.BROWSER_FILES
    real = remote_gate.suite_files(ROOT)
    small = [("a", 10), ("b", 9), ("c", 8), (browser, 1)]
    cases = [
        (small, set(), None),
        (small, {browser}, None),
        (small, set(), {"a": 1.0, "b": 50.0, "c": 50.0, browser: 0.1}),
        ([("a", 10), (browser, 500)], {"a"}, None),
        (real, set(), None),
        (real, set(round_gate.left_out("")), remote_gate.read_times(ROOT / remote_gate.TIMES_PATH)),
    ]
    for files, light, times in cases:
        for order in range(3):
            shuffled = files[:]
            random.Random(order).shuffle(shuffled)
            for n in (2, 4):
                shards = remote_gate.split(shuffled, n, light, times)
                assert browser in shards[0], (files, light, times, n)
                assert sorted(p for s in shards for p in s) == sorted(p for p, _ in files)


@pytest.mark.portable
def test_the_browser_file_still_weighs_on_its_shard() -> None:
    """653: the pinned file counts towards shard 1's load, so the rest deal around it: here it
    outweighs `a` and `b` together, which both land on shard 2."""
    [browser] = remote_gate.BROWSER_FILES
    files = [("a", 10), ("b", 9), (browser, 100)]
    assert remote_gate.split(files, 2, set()) == [[browser], ["a", "b"]]


def test_every_shard_requires_the_browser(tmp_path: Path) -> None:
    """653: every shard's pytest runs with `SDLC_BROWSER=required`, so a browser test with no
    Chromium fails on a runner rather than skipping, whatever the caller's env held."""
    root = _suite_root(tmp_path, {"tests/test_a.py": "# a\n"})
    for env in ({"CHANGED": "", "CHANGED_SET": "false"}, {"SDLC_BROWSER": "no"}):
        for i in (1, 2, 3, 4):
            assert remote_gate.shard_command(i, 4, root, env)[1]["SDLC_BROWSER"] == "required"


def test_only_shard_one_installs_chromium_in_the_shell() -> None:
    """653: `gate.yml`'s `playwright install` step does its work on shard 1 alone, guarded in
    the shell as the ruff steps are, never by an `if:` key, whose `skipped` step `verdict()`
    reads as a fallback; it keeps its own timeout."""
    [job] = yaml.safe_load(GATE_YML.read_text(encoding="utf-8"))["jobs"].values()
    [step] = [s for s in job["steps"] if s.get("name") == "playwright install"]
    assert "if" not in step
    run = step["run"].strip()
    shard = remote_gate.BROWSER_SHARD
    assert run.startswith(f'if [ "$SHARD" = {shard} ]; then ') and run.endswith("; fi"), run
    assert "playwright install --with-deps --only-shell chromium" in run
    assert step["timeout-minutes"] == 4


def _suite_root(root: Path, files: dict[str, str]) -> Path:
    """A scratch repo root pytest runs in: `testpaths = ["tests"]`, a conftest giving the
    `--round` option this repo's does, and `files` under it."""
    (root / "tests").mkdir(parents=True)
    (root / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\ntestpaths = ["tests"]\n', newline="\n"
    )
    (root / "conftest.py").write_text(
        "def pytest_addoption(parser):\n    parser.addoption('--round', action='store_true')\n",
        newline="\n",
    )
    for rel, text in files.items():
        (root / rel).write_text(text, newline="\n")
    return root


def test_a_shard_reads_the_trees_times(tmp_path: Path) -> None:
    """576: the runner splits by the times file the scratch commit carries at `TIMES_PATH`, and
    by size when it is missing or unreadable."""
    root = _suite_root(
        tmp_path,
        {"tests/test_big.py": "# " + "x" * 400 + "\n", "tests/test_small.py": "# x\n"},
    )
    env = {"CHANGED": "", "CHANGED_SET": "false"}
    assert remote_gate.shard_command(1, 2, root, env)[0] == ["tests/test_big.py"]
    times = root / remote_gate.TIMES_PATH
    times.write_text(json.dumps({"tests/test_small.py": 9.0, "tests/test_big.py": 1.0}))
    assert remote_gate.shard_command(1, 2, root, env)[0] == ["tests/test_small.py"]
    times.write_text("{not json")
    assert remote_gate.shard_command(1, 2, root, env)[0] == ["tests/test_big.py"]


def test_a_shard_prints_each_files_time(tmp_path: Path, capfd, monkeypatch) -> None:
    """576: a shard prints one tagged line per test file it ran with the seconds its tests took,
    a failing file's included, none for a file the round left out, and exits as pytest did."""
    monkeypatch.setattr(
        remote_gate, "PYTEST", [a if a != "auto" else "1" for a in remote_gate.PYTEST]
    )
    root = _suite_root(
        tmp_path,
        {
            "tests/test_slow.py": "import time\n\ndef test_slow():\n    time.sleep(0.3)\n",
            "tests/test_red.py": "def test_red():\n    assert False\n",
            "tests/test_retro.py": "def test_kept():\n    pass\n",
        },
    )
    code = remote_gate.shard(1, 1, root, dict(os.environ) | {"CHANGED": "", "CHANGED_SET": "true"})
    out = capfd.readouterr().out
    assert code == 1, out
    found = remote_gate.log_times(
        "\n".join(_log_line("gate (1)", "pytest", line) for line in out.splitlines())
    )
    assert set(found) == {"tests/test_slow.py", "tests/test_red.py"}, out
    # Each file's own seconds: the slow one's sleep, and the red one's less than that, never a
    # fixed ceiling a busy machine can pass (670 R15).
    assert found["tests/test_slow.py"] >= 0.3, found
    assert found["tests/test_red.py"] < found["tests/test_slow.py"], found


def _times_here(w: SimpleNamespace) -> Path:
    return w.repo / ".git" / remote_gate.TIMES_FILE


TIMES_LOG = "\n".join(
    [
        _log_line("gate (1)", "pytest", "\x1b[32mremote-gate-time 12.500 tests/test_a.py\x1b[0m"),
        _log_line("gate (2)", "UNKNOWN STEP", "remote-gate-time 3 tests/test_b.py"),
        _log_line("gate (3)", "Run uv sync --group dev", "remote-gate-time 99.0 tests/test_c.py"),
        _log_line("gate (4)", "pytest", "remote-gate-time soon tests/test_d.py"),
    ]
)


def _suite(w: SimpleNamespace, *names: str) -> None:
    """The checkout's suite as `suite_files()` reads it: `pyproject.toml`'s `testpaths` and each
    of `names` under `tests/`."""
    (w.repo / "pyproject.toml").write_text(
        '[tool.pytest.ini_options]\ntestpaths = ["tests"]\n', newline="\n"
    )
    (w.repo / "tests").mkdir(exist_ok=True)
    for name in names:
        (w.repo / "tests" / name).write_text("def test_it():\n    pass\n", newline="\n")


@pytest.mark.parametrize("outcome", ["pass", "red"])
def test_a_run_keeps_the_times_its_log_reports(world, capsys, fake_time, outcome) -> None:
    """576: after a run that reached its tests, the times its pytest steps' lines give are merged
    into the file in the git common dir, a file no line names keeping its time; the exit and all
    `run` prints are as without them. 588 (nit 2026-12-25-24): a file the tree no longer has, by
    the suite `split()` is given, drops out."""
    _suite(world, "test_a.py", "test_b.py", "test_kept.py")
    kept = _times_here(world)
    kept.write_text(json.dumps({"tests/test_old.py": 5.0, "tests/test_kept.py": 4.0,
                                "tests/test_a.py": 1.0}))  # fmt: skip
    view = {"pass": PASSED_RUN, "red": RED_RUN}[outcome]
    _plan(world, view=[{"out": view}], times=[{"out": TIMES_LOG + "\n"}])
    code, out = _gate(world, capsys)
    assert code == {"pass": 0, "red": 1}[outcome], out
    assert json.loads(kept.read_text(encoding="utf-8")) == {
        "tests/test_kept.py": 4.0,
        "tests/test_a.py": 12.5,
        "tests/test_b.py": 3.0,
    }
    assert "remote-gate-time" not in out and str(RUN) in out.splitlines()[-1], out
    asked = [c for c in _gh_calls(world) if "--log" in c]
    assert asked == [["run", "view", str(RUN), "--repo", MIRROR, "--log"]], asked


@pytest.mark.parametrize("how", ["no lines", "unreadable", "slow", "fallback"])
def test_unreadable_times_change_no_exit(world, capsys, fake_time, monkeypatch, how) -> None:
    """576: a log with no time lines, one that can't be read, a read that times out, or a run that
    never reached its tests leaves the kept times as they were and the exit as it would be."""
    kept = _times_here(world)
    kept.write_text('{"tests/test_a.py": 1.0}')
    before = kept.read_bytes()
    answers = {
        "no lines": {"times": [{"out": _log_line("gate (1)", "pytest", "1 passed") + "\n"}]},
        "unreadable": {"times": [{"code": 1, "err": "log not found"}]},
        "slow": {"times": [{"out": TIMES_LOG}]},
        "fallback": {"view": [{"out": _run([_job(1, "Run uv sync --group dev")])}],
                     "times": [{"out": TIMES_LOG}]},
    }[how]  # fmt: skip
    if how == "slow":

        def timed_out(log: str) -> dict:
            raise remote_gate.Fallback("`gh run` took over 120s")

        monkeypatch.setattr(remote_gate, "log_times", timed_out)
    _plan(world, **answers)
    code, out = _gate(world, capsys)
    assert code == (75 if how == "fallback" else 0), out
    assert kept.read_bytes() == before
    if how == "fallback":
        assert not [c for c in _gh_calls(world) if "--log" in c]


@pytest.mark.parametrize("how", ["no suite", "nothing new"])
def test_kept_times_drop_only_what_the_tree_lost(world, capsys, fake_time, how) -> None:
    """588 (nit 2026-12-25-24): a tree whose suite can't be read leaves the kept file as it was,
    deleted files' times and all; a merge that changes nothing writes nothing."""
    kept = _times_here(world)
    if how == "no suite":
        kept.write_text('{"tests/test_old.py": 5.0}')
    else:
        _suite(world, "test_a.py", "test_b.py")
        kept.write_text('{"tests/test_a.py": 12.5, "tests/test_b.py": 3.0}')
    os.utime(kept, ns=(0, 0))
    before = kept.read_bytes()
    _plan(world, times=[{"out": TIMES_LOG + "\n"}])
    code, out = _gate(world, capsys)
    assert code == 0, out
    assert kept.read_bytes() == before and kept.stat().st_mtime_ns == 0


def test_the_scratch_commit_carries_the_times(world, capsys, fake_time) -> None:
    """576: with times kept, the pushed tree holds them at `TIMES_PATH`, and still moves no
    status, index, `HEAD` or ref of the checkout's."""
    _times_here(world).write_text(json.dumps({"tests/test_a.py": 2.5}))
    before = _snapshot(world.repo)
    code, out = _gate(world, capsys)
    assert code == 0, out
    assert _snapshot(world.repo) == before
    [created] = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    files = set(_git(world.bare, "ls-tree", "-r", "--name-only", created[1]).split())
    assert remote_gate.TIMES_PATH in files and "new.txt" in files, files
    carried = _git(world.bare, "show", f"{created[1]}:{remote_gate.TIMES_PATH}")
    assert json.loads(carried) == {"tests/test_a.py": 2.5}
    assert not (world.repo / remote_gate.TIMES_PATH).exists()


# 657


def _impact_map(tests: dict[str, list[str]], files: list[str], commit: str = "a" * 40) -> dict:
    """A usable map, built now, of `files`, whose `tests` read the paths given them."""
    index = {f: i for i, f in enumerate(files)}
    return {
        "version": impact_gate.VERSION,
        "commit": commit,
        "built": impact_gate.now().strftime(impact_gate.STAMP),
        "files": files,
        "tests": {
            t: {"reads": [index[p] for p in reads], "seconds": 1.0, "whole": False}
            for t, reads in tests.items()
        },
    }


def _round_with_map(w: SimpleNamespace) -> tuple[dict, dict[str, str]]:
    """A map in the checkout's git common dir of its `HEAD`, and a round's variables it may
    narrow by, the map found as `SDLC_IMPACT_MAP` unset finds it."""
    head = _git(w.repo, "rev-parse", "HEAD").strip()
    m = _impact_map({"tests/test_a.py::test_a": ["tests/test_a.py"]},
                    ["tests/test_a.py", "tracked.txt"], commit=head)  # fmt: skip
    (w.repo / ".git" / impact_gate.MAP_FILE).write_text(json.dumps(m), encoding="utf-8")
    w.env = {k: v for k, v in w.env.items() if k != impact_gate.MAP_ENV}
    return m, {"SDLC_CHANGED": "tracked.txt", "SDLC_FORK": head}


def _pushed_files(w: SimpleNamespace) -> tuple[str, set[str]]:
    """The newest scratch commit pushed, and its tree's paths."""
    created = [p for p in _pushes(w.hook_log) if p[1] != ZERO][-1][1]
    return created, set(_git(w.bare, "ls-tree", "-r", "--name-only", created).split())


def test_the_scratch_commit_carries_the_impact_only_in_round_mode(world, capsys, fake_time) -> None:
    """657 R10: a round whose map `impact_gate.ruling()` lets narrow carries it, with the full
    changed paths, in one file at `IMPACT_PATH`, moving no status, index, `HEAD` or ref of the
    checkout's; a round it doesn't let narrow, `--full` and `--failed` carry none."""
    m, env = _round_with_map(world)
    before = _snapshot(world.repo)
    code, out = _gate(world, capsys, **env)
    assert code == 0, out
    assert _snapshot(world.repo) == before
    created, files = _pushed_files(world)
    assert remote_gate.IMPACT_PATH in files and "new.txt" in files, files
    carried = json.loads(_git(world.bare, "show", f"{created}:{remote_gate.IMPACT_PATH}"))
    assert carried == {"map": m, "changed": ["tracked.txt"]}
    assert not (world.repo / remote_gate.IMPACT_PATH).exists()
    code, out = _gate(world, capsys, **(env | {"SDLC_CHANGED": "tracked.txt\nnew.txt"}))
    assert code == 0 and remote_gate.IMPACT_PATH not in _pushed_files(world)[1], out
    for mode, extra in (("full", {}), ("failed", _red_record(world.tmp, IDS))):
        code = remote_gate.run(world.repo, world.env | env | extra, mode)
        assert code == 0, capsys.readouterr()
        assert remote_gate.IMPACT_PATH not in _pushed_files(world)[1], mode


@pytest.mark.parametrize("step", ["ruling", "write"])
def test_a_failed_impact_carry_leaves_the_tree_as_added(
    world, capsys, fake_time, monkeypatch, step
) -> None:
    """657 R10: a carry that fails at any step leaves the index as `git add -A` made it, less any
    `IMPACT_PATH`: the gate runs and passes, its tree holds the worktree and no `IMPACT_PATH`."""
    _, env = _round_with_map(world)

    def broken(*args, **kwargs):
        raise OSError("the carry broke")

    target = {"ruling": (impact_gate, "ruling"), "write": (remote_gate.json, "dumps")}[step]
    monkeypatch.setattr(*target, broken)
    if step == "write":
        monkeypatch.setattr(remote_gate.Gate, "carry_times", lambda self, folder, env: None)
    code, out = _gate(world, capsys, **env)
    assert code == 0, out
    files = _pushed_files(world)[1]
    assert remote_gate.IMPACT_PATH not in files and {"new.txt", "staged.txt"} <= files, files


@pytest.mark.parametrize("how", ["no usable map", "a failed carry"])
def test_a_planted_impact_file_never_reaches_the_runner(
    world, capsys, fake_time, monkeypatch, how
) -> None:
    """657 patch R1 (F2): an untracked `IMPACT_PATH` in the worktree, which `git add -A` stages,
    is taken out of the scratch commit when the carry carries nothing, whether no map is usable or
    the carry fails; the gate still passes, and the worktree's file is left where it was."""
    planted = world.repo / remote_gate.IMPACT_PATH
    planted.parent.mkdir(parents=True, exist_ok=True)
    planted.write_text('{"map": {}, "changed": []}\n', encoding="utf-8", newline="\n")
    env: dict[str, str] = {}
    if how == "a failed carry":
        _, env = _round_with_map(world)

        def broken(*args, **kwargs):
            raise OSError("the carry broke")

        monkeypatch.setattr(remote_gate.json, "dumps", broken)
        monkeypatch.setattr(remote_gate.Gate, "carry_times", lambda self, folder, env: None)
    code, out = _gate(world, capsys, **env)
    assert code == 0, out
    files = _pushed_files(world)[1]
    assert remote_gate.IMPACT_PATH not in files and "new.txt" in files, files
    assert planted.is_file()


def test_the_impact_path_is_ignored() -> None:
    """657 patch R1 (F2): `.gitignore` names `IMPACT_PATH`, so `git add -A` never stages one."""
    lines = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert remote_gate.IMPACT_PATH in lines


def _carry(root: Path, m: dict, changed: list[str]) -> Path:
    path = root / remote_gate.IMPACT_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"map": m, "changed": changed}), encoding="utf-8")
    return path


def test_a_shard_narrows_as_the_local_round_does(tmp_path: Path) -> None:
    """657 R11: with the carried file and `changed_set` true, a shard's pytest is told the file in
    `SDLC_IMPACT_MAP` and the full paths in `SDLC_CHANGED`, and collects what `narrow()` keeps of
    the same tests for the same paths; without the file, or with `changed_set` false, it is told
    no map; `SDLC_BROWSER=required` in every case."""
    target = "tests/test_failed_gate.py"
    listed = subprocess.run(
        [sys.executable, "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider", target],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
    )  # fmt: skip
    ids = [line for line in listed.stdout.splitlines() if "::" in line]
    held = {ids[0]: [target, "docs/REFERENCE.md"], **{i: [target] for i in ids[1:]}}
    m = _impact_map(held, ["README.md", "docs/REFERENCE.md", target])
    root = _suite_root(tmp_path / "root", {})
    env = {"CHANGED": "", "CHANGED_SET": "false"}
    assert remote_gate.shard_command(1, 1, root, env)[1][impact_gate.MAP_ENV] == ""
    path = _carry(root, m, ["docs/REFERENCE.md"])
    run_env = remote_gate.shard_command(1, 1, root, env)[1]
    assert run_env[impact_gate.MAP_ENV] == "" and "SDLC_CHANGED" not in run_env, "unset: no map"
    run_env = remote_gate.shard_command(1, 1, root, env | {"CHANGED_SET": "true"})[1]
    assert run_env[impact_gate.MAP_ENV] == str(path), run_env
    assert run_env["SDLC_CHANGED"] == "docs/REFERENCE.md"
    assert run_env[remote_gate.BROWSER_ENV] == "required"
    base = {k: v for k, v in os.environ.items() if not k.startswith(("PYTEST_", "SDLC_"))}
    keep = (impact_gate.MAP_ENV, "SDLC_CHANGED", remote_gate.BROWSER_ENV)
    ran = subprocess.run(
        [sys.executable, "-m", "pytest", "--co", "-q", "-p", "no:cacheprovider", "--round",
         target],
        cwd=ROOT, env=base | {k: run_env[k] for k in keep}, capture_output=True, text=True,
        encoding="utf-8",
    )  # fmt: skip
    collected = [line for line in ran.stdout.splitlines() if "::" in line]
    items = [SimpleNamespace(nodeid=i) for i in ids]
    kept = [i.nodeid for i in impact_gate.narrow(items, m, ["docs/REFERENCE.md"])[0]]
    assert collected == kept == [ids[0]], ran.stdout[-500:] + ran.stderr[-500:]
    path.unlink()
    run_env = remote_gate.shard_command(1, 1, root, env | {"CHANGED_SET": "true"})[1]
    assert run_env[impact_gate.MAP_ENV] == "" and run_env["SDLC_CHANGED"] == ""
    assert run_env[remote_gate.BROWSER_ENV] == "required"


def test_split_weighs_the_kept_tests_and_keeps_the_browser_pin() -> None:
    """657 R11: a file weighs the share of its map-held tests' seconds the map keeps, nothing when
    it cut them all, and its whole weight when the map holds none of its tests; a browser file
    still rides `BROWSER_SHARD`."""
    a, b, c = "tests/test_a.py", "tests/test_b.py", "tests/test_c.py"
    browser = remote_gate.BROWSER_FILES[0]
    m = _impact_map(
        {f"{a}::t1": [a], f"{a}::t2": [a], f"{b}::t1": [b, "docs/x.md"], f"{b}::t2": [b]},
        ["docs/x.md", a, b],
    )
    shares = impact_gate.shares(m, ["docs/x.md"])
    assert shares == {a: 0.0, b: 0.5}
    files = [(a, 100), (b, 100), (c, 100), (browser, 10)]
    times = {a: 10.0, b: 10.0, c: 10.0}
    assert remote_gate.split(files, 2, set(), times, shares) == [[a, b, browser], [c]]
    assert remote_gate.split(files, 2, set(), times) == [[b, browser], [a, c]]
    cut_all = remote_gate.split(files, 2, set(), times, {browser: 0.0, a: 0.0, b: 0.0})
    assert cut_all == [[browser, c], [a, b]], "the pin holds, and cut files weigh nothing"


def test_a_narrowed_file_reports_no_time(tmp_path: Path, capfd, monkeypatch) -> None:
    """657 R12: a shard prints no time for a file the carried map cut any test of, and still
    prints one for a file it cut nothing of."""
    monkeypatch.setattr(
        remote_gate, "PYTEST", [a if a != "auto" else "1" for a in remote_gate.PYTEST]
    )
    root = _suite_root(
        tmp_path,
        {
            "tests/test_cut.py": "def test_cut():\n    pass\n\ndef test_in():\n    pass\n",
            "tests/test_kept.py": "def test_kept():\n    pass\n",
        },
    )
    cut, kept = "tests/test_cut.py", "tests/test_kept.py"
    m = _impact_map(
        {f"{cut}::test_cut": [cut], f"{cut}::test_in": [cut, "docs/x.md"],
         f"{kept}::test_kept": [kept, "docs/x.md"]},
        ["docs/x.md", cut, kept],
    )  # fmt: skip
    _carry(root, m, ["docs/x.md"])
    env = dict(os.environ) | {"CHANGED": "", "CHANGED_SET": "true"}
    assert remote_gate.shard(1, 1, root, env) == 0
    out = capfd.readouterr().out
    found = remote_gate.log_times(
        "\n".join(_log_line("gate (1)", "pytest", line) for line in out.splitlines())
    )
    assert set(found) == {kept}, out


# R10


def test_polls_are_spaced(world, capsys, fake_time, monkeypatch) -> None:
    """R10: the run is looked for and read at least `POLL` apart, by `gh run view --json`, never
    `gh run watch`."""
    _plan(
        world,
        list=[
            {"out": []},
            {"out": []},
            {"out": [{"databaseId": RUN, "displayTitle": "gate {id}"}]},
        ],
        view=[{"out": GOING_RUN}, {"out": GOING_RUN}, {"out": GOING_RUN}, {"out": PASSED_RUN}],
    )
    seen: list[tuple[float, list[str]]] = []
    real = remote_gate.Gate.gh

    def gh(self, *args):
        seen.append((fake_time.now, list(args)))
        return real(self, *args)

    monkeypatch.setattr(remote_gate.Gate, "gh", gh)
    code, out = _gate(world, capsys)
    assert code == 0, out
    # 576: the one `--log` read, of the times, comes after the verdict, and is no poll.
    logs = [i for i, (_, args) in enumerate(seen) if "--log" in args]
    assert logs == [len(seen) - 1], seen
    seen = [each for each in seen if "--log" not in each[1]]
    for kind in (["run", "list"], ["run", "view"]):
        times = [at for at, args in seen if args[:2] == kind]
        assert len(times) >= 3, (kind, times)
        assert all(b - a >= remote_gate.POLL for a, b in zip(times, times[1:], strict=False)), (
            kind,
            times,
        )
    views = [args for _, args in seen if args[:2] == ["run", "view"]]
    assert all("--json" in args for args in views)
    assert not [args for _, args in seen if "watch" in args]
    assert remote_gate.POLL >= 30


# R11


@pytest.mark.portable
def test_the_verdict_by_how_the_run_ended() -> None:
    """R11: 0 for every job and step a success, 1 for a failed gate step, 75 for anything else,
    and nothing yet for a run still going."""
    ok = [_job(n) for n in (1, 2, 3, 4)]
    cases = {
        "passed": (PASSED_RUN, 0),
        "pytest red": (RED_RUN, 1),
        "ruff red": (_run([_job(1, "ruff check"), *ok[1:]]), 1),
        "format red": (_run([_job(1, "ruff format --check"), *ok[1:]]), 1),
        "setup failed": (_run([_job(1, "Run uv sync --group dev"), *ok[1:]]), 75),
        "cancelled": (_run(ok, conclusion="cancelled"), 75),
        "startup failure": (_run([], conclusion="startup_failure"), 75),
        "no steps": (_run([_job(1, steps=[], conclusion="failure"), *ok[1:]]), 75),
        "no jobs": (_run([], conclusion="failure"), 75),
        "no pytest": (
            _run([_job(1, steps=[s for s in _job(1)["steps"] if s["name"] != "pytest"]), *ok[1:]]),
            75,
        ),
    }
    for name, (run, code) in cases.items():
        said = remote_gate.verdict(run)
        assert said is not None and said[0] == code, (name, said)
        assert said[1], name
    assert remote_gate.verdict(GOING_RUN) is None
    assert remote_gate.verdict(QUEUED_RUN) is None
    assert not remote_gate.started(QUEUED_RUN) and remote_gate.started(GOING_RUN)


@pytest.mark.parametrize("how", ["never found", "never started", "startup failure"])
def test_a_run_that_never_reaches_its_tests_falls_back(world, capsys, fake_time, how) -> None:
    """R11: a run never found within `START_WAIT`, one with no job out of the queue by then, and
    one that failed to start each exit 75, a run still going cancelled, and the ref deleted."""
    _plan(
        world,
        **{
            "never found": {"list": [{"out": []}]},
            "never started": {"view": [{"out": QUEUED_RUN}]},
            "startup failure": {"view": [{"out": _run([], conclusion="startup_failure")}]},
        }[how],
    )
    code, out = _gate(world, capsys)
    assert code == 75, out
    cancels = [c for c in _gh_calls(world) if c[:2] == ["run", "cancel"]]
    assert len(cancels) == (1 if how == "never started" else 0), cancels
    if how != "startup failure":
        assert fake_time.now - 1000 >= remote_gate.START_WAIT
    assert [p[1] for p in _pushes(world.hook_log)][-1] == ZERO, "the ref is deleted"


# R12


def test_a_red_run_ends_with_its_failures(world, capsys, fake_time) -> None:
    """R12: a red run prints its gate steps' log lines bare (no job, step or timestamp, no
    colour), then at most 60 lines naming what failed, then the run's number, last; so an
    80-line tail names the failing tests."""
    failed = [f"FAILED tests/test_x.py::test_{n:03} - assert 1 == 2" for n in range(100)]
    log = [
        _log_line("gate (1)", "Set up job", "\ufeffPrepare workflow directory"),
        _log_line(
            "gate (1)",
            "ruff check",
            "\x1b[1mscripts/a.py\x1b[0m:3:1: F401 `os` imported but unused",
        ),
        _log_line("gate (1)", "ruff format --check", "Would reformat: scripts/b.py"),
        *(_log_line("gate (2)", "pytest", f"\x1b[31m{line}\x1b[0m") for line in failed),
        _log_line("gate (2)", "pytest", "ERROR tests/test_y.py::test_z - RuntimeError"),
        _log_line(
            "gate (2)", "pytest", "\x1b[31m===== 100 failed, 900 passed in 200s =====\x1b[0m"
        ),
    ]
    _plan(world, view=[{"out": RED_RUN}], logs=[{"out": "\n".join(log) + "\n"}])
    code, out = _gate(world, capsys)
    assert code == 1, out
    lines = out.splitlines()
    assert str(RUN) in lines[-1] and "red" in lines[-1], lines[-1]
    assert "\x1b" not in out and "2026-12-25T" not in out and "\t" not in out
    assert "Prepare workflow directory" not in out, "a setup step's lines are left out"
    assert "scripts/a.py:3:1: F401 `os` imported but unused" in lines
    header = lines.index("The remote gate's failures:")
    block = lines[header:-1]
    assert len(block) <= 60, len(block)
    assert block[1] == "scripts/a.py:3:1: F401 `os` imported but unused"
    assert block[2] == "Would reformat: scripts/b.py"
    assert block[3] == failed[0] and block[-1].startswith("... and "), block[-3:]
    assert lines[header] in lines[-80:], "the summary's start is in the record's 80-line tail"


@pytest.mark.portable
def test_the_summary_keeps_every_failure_it_can() -> None:
    """R12: under the cap every failure is named, and the bare lines come from gate steps alone."""
    lines = remote_gate.failure_lines(
        "\n".join(
            [
                _log_line("gate (1)", "pytest", "FAILED tests/test_a.py::test_b - boom"),
                _log_line("gate (1)", "Run uv sync --group dev", "FAILED to resolve"),
                _log_line("gate (3)", "UNKNOWN STEP", "ERROR tests/test_c.py - ImportError"),
                "a line with no tabs",
            ]
        )
    )
    assert lines == ["FAILED tests/test_a.py::test_b - boom", "ERROR tests/test_c.py - ImportError"]
    assert remote_gate.summary(lines) == ["The remote gate's failures:", *lines]


# R13


@pytest.mark.portable
def test_the_redactor_replaces_every_mention() -> None:
    """R13: the mirror's URLs, its name in any case, and the runner's checkout path go."""
    redact = remote_gate.redactor(MIRROR)
    text = (
        f"To {URL}\n https://github.com/{MIRROR}/actions/runs/1 {MIRROR.upper()} "
        f"git@github.com:{MIRROR}.git runner/work/gate-mirror/gate-mirror/tests/test_a.py"
    )
    clean = redact(text)
    assert "gate-owner" not in clean.lower() and "gate-mirror" not in clean, clean
    assert clean.count("the gate mirror") == 4, clean
    assert "runner/work/<checkout>/tests/test_a.py" in clean, clean


def test_output_never_names_the_mirror(world, capsys, fake_time) -> None:
    """R13: whatever git, the hook and `gh` say of the mirror, nothing `run` prints names it."""
    said = f"error: {URL} and {MIRROR} and https://github.com/{MIRROR}\n"
    loud = {
        key: [answer | {"err": said} for answer in answers]
        for key, answers in world.answers.items()
    }
    red_log = _log_line("gate (2)", "pytest", f"FAILED tests/test_a.py::test_b - {URL} {MIRROR}")
    scenarios = [
        (
            {
                "view": [{"out": RED_RUN, "err": said}],
                "logs": [{"out": red_log + "\n", "err": said}],
            },
            1,
        ),
        ({"dispatch": [{"code": 1, "err": said}]}, 75),
        ({"login": [{"code": 1, "err": said}]}, 75),
        ({"contents": [{"code": 1, "err": said}]}, 75),
        ({"private": [{"code": 1, "err": said}]}, 75),
    ]
    printed = []
    for answers, want in scenarios:
        world.refuse.write_text("1\n", newline="\n")
        _plan(world, **(loud | answers))
        code, out = _gate(world, capsys)
        assert code == want, out
        printed.append(out)
    everything = "\n".join(printed)
    assert "refused" in everything and "FAILED tests/test_a.py::test_b" in everything
    assert "gate-owner" not in everything.lower(), everything
    assert URL not in everything and MIRROR not in everything


# R14


def test_a_spent_budget_cancels_and_falls_back(world, capsys, fake_time) -> None:
    """R14: a run still going when `BUDGET` is spent is cancelled, its ref deleted, and `run`
    exits 75 so the local round gate runs."""
    _plan(world, view=[{"out": GOING_RUN}])
    code, out = _gate(world, capsys)
    assert code == 75 and "budget" in out, out
    assert remote_gate.BUDGET <= fake_time.now - 1000 < remote_gate.BUDGET + 2 * remote_gate.POLL
    assert [c for c in _gh_calls(world) if c[:2] == ["run", "cancel"]], "cancelled"
    assert [p[1] for p in _pushes(world.hook_log)][-1] == ZERO, "the ref is deleted"


def test_the_budget_fits_the_gate_timeout() -> None:
    """567 R13: `BUDGET` and then five minutes of the validates fit in the factory's
    `GATE_TIMEOUT`, which a fallback's local round gate now has a whole one of, and no job of
    `gate.yml` may run longer than `BUDGET`."""
    assert remote_gate.BUDGET + 5 * 60 <= _factory().GATE_TIMEOUT
    jobs = yaml.safe_load(GATE_YML.read_text(encoding="utf-8"))["jobs"]
    for name, job in jobs.items():
        assert 0 < job["timeout-minutes"] * 60 <= remote_gate.BUDGET, name


def test_the_install_step_times_out_before_the_job() -> None:
    """600: `gate.yml`'s playwright install step has a `timeout-minutes` of its own, under its
    job's, so a stalled install fails its step, a 75, and the run ends with the other shards."""
    jobs = yaml.safe_load(GATE_YML.read_text(encoding="utf-8"))["jobs"]
    for name, job in jobs.items():
        [step] = [s for s in job["steps"] if "playwright install" in s.get("run", "")]
        assert 0 < step.get("timeout-minutes", 0) < job["timeout-minutes"], name


@pytest.mark.real_gh
def test_every_gh_call_names_github_com(world, capsys, fake_time) -> None:
    """567 R14 (nit 2026-12-25-14): with the caller's `GH_HOST` another host, every `gh api` call
    ends `--hostname github.com`, and every call, the `--repo` ones included, is given
    `GH_HOST=github.com`: the host the push always reaches."""
    _plan(world, view=[{"out": RED_RUN}])
    code, out = _gate(world, capsys, GH_HOST="ghe.example.invalid")
    assert code == 1, out
    calls = _gh_calls(world)
    api = [c for c in calls if c[:1] == ["api"]]
    assert len(api) == 3 and all(c[-2:] == ["--hostname", "github.com"] for c in api), api
    hosts = Path(f"{world.gh_log}.host").read_text(encoding="utf-8").splitlines()
    assert len(hosts) == len(calls) and set(hosts) == {"github.com"}, hosts


# 669: the stand-in `gh` answered in this process


GATE_CALLS = [
    ["api", "user", "--jq", ".login", "--hostname", "github.com"],
    ["api", f"repos/{MIRROR}", "--jq", ".private", "--hostname", "github.com"],
    ["api", f"repos/{MIRROR}/contents/.github/workflows/gate.yml", "--hostname", "github.com"],
    ["workflow", "run", "gate.yml", "--repo", MIRROR, "-f", "id=g-669"],
    ["run", "list", "--repo", MIRROR, "--json", "databaseId,displayTitle"],
    ["run", "view", str(RUN), "--repo", MIRROR, "--json", "status,conclusion,jobs"],
    ["run", "view", str(RUN), "--repo", MIRROR, "--json", "status,conclusion,jobs"],
    ["run", "view", str(RUN), "--repo", MIRROR, "--log-failed"],
    ["run", "view", str(RUN), "--repo", MIRROR, "--log"],
    ["run", "cancel", str(RUN), "--repo", MIRROR],
    ["frobnicate"],
]


@pytest.mark.real_gh
def test_the_gate_stub_answers_alike_both_ways(world) -> None:
    """669 R12: one plan and one list of `Gate.gh` calls, through the shim as a process and in
    this process, give the same answers, log lines and per-kind counters."""
    plan = world.answers | {
        "view": [{"out": GOING_RUN}, {"out": PASSED_RUN}],
        "logs": [{"out": "one\r\ntwo\rthree"}],
        "cancel": [{"code": 1, "err": "gone {id}\r\n"}],
    }
    real = remote_gate.Gate.gh
    sides = {}
    for side, call in (("process", real), ("in-process", _gate_gh(world, real))):
        log, plan_file = world.tmp / f"{side}.log", world.tmp / f"{side}.plan.json"
        plan_file.write_text(json.dumps(plan), newline="\n")
        gate = remote_gate.Gate(
            world.repo, world.env | {"GH_LOG": str(log), "GH_PLAN": str(plan_file)}
        )
        answers = [call(gate, *argv) for argv in GATE_CALLS]
        sides[side] = (
            [(a.args, a.returncode, a.stdout, a.stderr) for a in answers],
            log.read_text(encoding="utf-8"),
            Path(f"{log}.host").read_text(encoding="utf-8"),
            {p.name.rsplit(".", 1)[1]: p.read_text(encoding="utf-8")
             for p in world.tmp.glob(f"{side}.plan.json.*")},
        )  # fmt: skip
    assert sides["process"] == sides["in-process"]
    answered = sides["process"][0]
    assert answered[-2][1:] == (1, "", "gone g-669\n"), answered[-2]
    assert answered[-4][2] == "one\ntwo\nthree", "read as text mode reads it"


def test_a_gate_run_starts_no_gh_process(world, capsys, fake_time, no_gh_process) -> None:
    """669 R12: with no `real_gh` mark, a passing gate run's `gh` calls are answered in this
    process, and logged as the shim logs them."""
    code, out = _gate(world, capsys)
    assert code == 0, out
    assert no_gh_process == []
    calls = _gh_calls(world)
    assert [c[:2] for c in calls if c[:1] == ["run"]][:2] == [["run", "list"], ["run", "view"]]
    assert ["api", "user"] in [c[:2] for c in calls]


# R15


def _pushed_refs(bare: Path) -> set[str]:
    return set(_git(bare, "for-each-ref", "--format=%(refname)", "refs/gates/").split())


@pytest.mark.parametrize("sig", ["SIGTERM", "SIGINT", "SIGHUP"])
@pytest.mark.real_gh
def test_a_signal_cancels_and_removes_the_ref(world, sig) -> None:
    """R15: a real `run` sent a signal while it polls cancels the run, deletes its ref and
    exits."""
    _plan(world, view=[{"out": GOING_RUN}])
    proc = subprocess.Popen(
        [sys.executable, str(ROOT / "tests" / "remote_gate.py"), "run"], cwd=world.repo,
        env=world.env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True,
        encoding="utf-8",
    )  # fmt: skip
    try:
        for _ in range(300):
            if any(c[:2] == ["run", "view"] for c in _gh_calls(world)):
                break
            time.sleep(0.1)
        else:
            pytest.fail("the run was never polled")
        time.sleep(0.3)
        proc.send_signal(getattr(signal, sig))
        out, _ = proc.communicate(timeout=120)
    finally:
        if proc.poll() is None:
            proc.kill()
    assert proc.returncode == 128 + getattr(signal, sig), out
    assert [c for c in _gh_calls(world) if c[:2] == ["run", "cancel"]], out
    assert _pushed_refs(world.bare) == set(), out
    assert [p[1] for p in _pushes(world.hook_log)][-1] == ZERO, out


def test_stale_own_refs_are_swept_and_no_other(world, capsys, fake_time) -> None:
    """R15: a run deletes its own login's refs older than `STALE`, and leaves a fresh one of its
    own, another login's and one whose stamp it can't read."""
    import datetime as dt

    at = dt.datetime.now(dt.UTC)
    old = (at - dt.timedelta(seconds=remote_gate.STALE + 600)).strftime(remote_gate.STAMP)
    fresh = (at - dt.timedelta(minutes=10)).strftime(remote_gate.STAMP)
    head = _git(world.bare, "rev-parse", "main").strip()
    refs = {
        "stale": f"refs/gates/{LOGIN}/{old}-aaaaaaaa",
        "fresh": f"refs/gates/{LOGIN}/{fresh}-bbbbbbbb",
        "other": f"refs/gates/someone/{old}-cccccccc",
        "odd": f"refs/gates/{LOGIN}/not-a-stamp",
    }
    for ref in refs.values():
        _git(world.bare, "update-ref", ref, head)
    code, out = _gate(world, capsys)
    assert code == 0, out
    assert _pushed_refs(world.bare) == {refs["fresh"], refs["other"], refs["odd"]}
    deleted = [p[2] for p in _pushes(world.hook_log) if p[1] == ZERO]
    assert refs["stale"] in deleted and refs["other"] not in deleted


# 572 R11, R12: the full and failed modes, a landing's gate and a bisect's.

IDS = ["tests/test_a.py::test_one", "tests/test_b.py::test_two[x y]"]


def _red_record(tmp: Path, ids: list[str]) -> dict[str, str]:
    """`SDLC_RED_GATE` and `SDLC_RED_ATTEMPT` naming a red landing record whose tail names `ids`
    as pytest's failures (none named when `ids` is empty)."""
    tail = [f"FAILED {i} - assert False" for i in ids]
    tail.append(f"{len(ids)} failed, 9 passed in 2.00s" if ids else "Found 1 error.")
    body = "".join(f"    {line}\n" for line in tail)
    path = tmp / "red" / "land-1.gate.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "GATE: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nCommand: ./check.sh --remote\nBuild: abc\n"
        f"Exit: 1\n\nLast 80 lines of its output:\n\n{body}",
        encoding="utf-8",
        newline="\n",
    )
    return {"SDLC_RED_GATE": str(path), "SDLC_RED_ATTEMPT": "1"}


def _dispatched(w: SimpleNamespace) -> dict[str, str]:
    [dispatch] = [c for c in _gh_calls(w) if c[:2] == ["workflow", "run"]]
    return dict(a.split("=", 1) for a in dispatch if "=" in a)


def test_a_full_run_dispatches_with_nothing_changed(world, capsys, fake_time) -> None:
    """572 R11: `run --full` dispatches `changed=""` and `changed_set=false` whatever the
    caller's `SDLC_CHANGED` holds, so the runner leaves nothing out; `run` alone still passes
    the round's."""
    code = remote_gate.run(world.repo, world.env | {"SDLC_CHANGED": "scripts/retro.py"}, "full")
    assert code == 0, capsys.readouterr()
    fields = _dispatched(world)
    assert (fields["changed"], fields["changed_set"]) == ("", "false"), fields
    [created] = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    message = _git(world.bare, "log", "-1", "--format=%B", created[1]).strip()
    assert message == f"gate {fields['id']}", message


def test_a_failed_run_carries_the_ids_in_the_scratch_commit(world, capsys, fake_time) -> None:
    """572 R11: `run --failed` reads the red record's ids here (`failed_gate.named()`) and writes
    them into the scratch commit's message, one `Failed: <id>` line each after the `gate <id>`
    subject, dispatching `changed=""` and `changed_set=false`."""
    env = world.env | _red_record(world.tmp, IDS) | {"SDLC_CHANGED": "scripts/retro.py"}
    code = remote_gate.run(world.repo, env, "failed")
    assert code == 0, capsys.readouterr()
    fields = _dispatched(world)
    assert (fields["changed"], fields["changed_set"]) == ("", "false"), fields
    [created] = [p for p in _pushes(world.hook_log) if p[1] != ZERO]
    message = _git(world.bare, "log", "-1", "--format=%B", created[1]).strip()
    assert message == f"gate {fields['id']}\n\n" + "\n".join(f"Failed: {i}" for i in IDS), message
    assert remote_gate.failed_ids(message) == IDS


@pytest.mark.parametrize("record", ["unset", "unnamed"])
def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:
    """572 R11: `run --failed` with no record, or one naming no ids, exits 75 saying why and
    naming `./check.sh --failed`, having pushed nothing and called no `gh`."""
    env = world.env if record == "unset" else world.env | _red_record(world.tmp, [])
    code, out = remote_gate.run(world.repo, env, "failed"), capsys.readouterr().out
    assert code == 75 and "names no failed test ids" in out, out
    assert "./check.sh --failed." in out, out
    assert _pushes(world.hook_log) == [] and _gh_calls(world) == []


@pytest.mark.parametrize(
    ("mode", "local"),
    [("round", "./check.sh --round"), ("full", "./check.sh"), ("failed", "./check.sh --failed")],
)
def test_each_mode_falls_back_naming_its_local_gate(world, capsys, mode, local) -> None:
    """572 R11: each mode's fallback line names the gate to run here."""
    _git(world.repo, "config", "--unset", KEY)
    code = remote_gate.run(world.repo, world.env | _red_record(world.tmp, IDS), mode)
    out = capsys.readouterr().out
    assert code == 75 and out.rstrip().endswith(f"The gate to run here: {local}."), out


@pytest.mark.portable
def test_main_refuses_any_other_arguments(monkeypatch, capsys) -> None:
    """572 R11: `main()` takes `run`, `run --full`, `run --failed` and `shard <i> <n>`, each to
    its mode, and exits 2 on anything else, running nothing."""
    modes = []
    monkeypatch.setattr(remote_gate, "run", lambda root, env, mode="round": modes.append(mode) or 0)
    monkeypatch.setattr(remote_gate, "shard", lambda i, n, root, env: modes.append((i, n)) or 0)
    for args in (["run"], ["run", "--full"], ["run", "--failed"], ["shard", "2", "4"]):
        assert remote_gate.main(args) == 0, args
    assert modes == ["round", "full", "failed", (2, 4)]
    refused = [[], ["run", "--round"], ["run", "--full", "--failed"], ["run", "--remote"]]
    refused += [["--full"], ["shard", "1"], ["shard", "5", "4"], ["run", "--full", "x"]]
    for args in refused:
        assert remote_gate.main(args) == 2, args
    assert modes == ["round", "full", "failed", (2, 4)], "nothing ran on a refusal"
    assert "run [--full | --failed]" in capsys.readouterr().err


@pytest.mark.portable
def test_a_full_run_s_shards_hold_the_whole_suite() -> None:
    """572 R12: with no `Failed:` line and `CHANGED_SET=false`, the four shards hold every test
    file pytest would collect, each once, none weighed as left out, and pytest runs `--round`
    with no `SDLC_CHANGED`, which deselects nothing."""
    every = sorted(path for path, _ in remote_gate.suite_files(ROOT))
    told = {"CHANGED": "", "CHANGED_SET": "false", "SDLC_CHANGED": "x"}
    runs = [remote_gate.shard_command(i, 4, ROOT, told) for i in (1, 2, 3, 4)]
    assert sorted(p for files, _ in runs for p in files) == every
    assert all("SDLC_CHANGED" not in env and remote_gate.IDS_ENV not in env for _, env in runs)
    assert round_gate.left_out(None) == [], "--round with SDLC_CHANGED unset leaves out nothing"
    # 576: split by the times the scratch commit carries, as `shard_command` is, on a runner.
    times = remote_gate.read_times(ROOT / remote_gate.TIMES_PATH)
    split = remote_gate.split(remote_gate.suite_files(ROOT), 4, set(), times)
    assert split == [f for f, _ in runs]
    assert remote_gate.pytest_args([]) == remote_gate.PYTEST and "--round" in remote_gate.PYTEST


def test_a_failed_run_s_shards_run_the_named_ids_alone(tmp_path, monkeypatch) -> None:
    """572 R12: on a checkout whose `HEAD` message holds `Failed:` lines, each shard runs its
    files told `--failed` in `--round`'s place, with `SDLC_FAILED_IDS` the ids, one a line, and
    `SDLC_CHANGED` unset."""
    repo = tmp_path / "repo"
    (repo / "tests").mkdir(parents=True)
    (repo / "pyproject.toml").write_text('[tool.pytest.ini_options]\ntestpaths = ["tests"]\n')
    (repo / "tests" / "test_a.py").write_text("def test_one():\n    pass\n")
    _git(tmp_path, "init", "-q", "-b", "main", str(repo))
    _git(repo, "add", "-A")
    message = "gate x\n\n" + "\n".join(f"Failed: {i}" for i in IDS)
    _git(repo, "-c", "user.name=t", "-c", "user.email=t@example.com", "commit", "-q", "-m", message)
    seen, real = {}, subprocess.run

    def ran(argv, **kwargs):
        if argv[0] == "git":
            return real(argv, **kwargs)
        seen.update(argv=argv, env=kwargs["env"])
        return SimpleNamespace(returncode=5)

    monkeypatch.setattr(remote_gate.subprocess, "run", ran)
    env = {"CHANGED": "", "CHANGED_SET": "false", "SDLC_CHANGED": "x"}
    assert remote_gate.shard(1, 1, repo, env) == 5, "pytest's own exit, which --failed reads"
    assert "--failed" in seen["argv"] and "--round" not in seen["argv"], seen["argv"]
    assert seen["argv"][-1] == "tests/test_a.py"
    assert seen["env"][remote_gate.IDS_ENV] == "\n".join(IDS) and "SDLC_CHANGED" not in seen["env"]


# R16


@pytest.mark.portable
def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:
    """R16: `gate.yml` runs on dispatch alone, reads and nothing more, names its run by the id,
    runs four shards that don't stop one another, gives its inputs to steps through `env:` alone,
    names its gate steps as `verdict()` reads them, and runs ruff on shard 1 alone."""
    text = GATE_YML.read_text(encoding="utf-8")
    flow = yaml.safe_load(text)
    on = flow.get("on", flow.get(True))
    assert list(on) == ["workflow_dispatch"], on
    assert set(on["workflow_dispatch"]["inputs"]) == {"ref", "id", "changed", "changed_set"}
    assert flow["permissions"] == {"contents": "read"}
    assert "secrets." not in text
    assert flow["run-name"] == "gate ${{ inputs.id }}"
    [job] = flow["jobs"].values()
    assert job["strategy"]["fail-fast"] is False
    assert job["strategy"]["matrix"]["shard"] == [1, 2, 3, 4]
    for step in job["steps"]:
        run = step.get("run", "")
        assert "${{ inputs." not in run and "${{ github.event" not in run, run
    steps = {step.get("name"): step for step in job["steps"]}
    assert set(remote_gate.GATE_STEPS) <= set(steps)
    for name in ("ruff check", "ruff format --check"):
        run = steps[name]["run"]
        assert run.startswith('if [ "$SHARD" = 1 ]; then ') and run.rstrip().endswith("; fi"), run
    assert (
        steps["pytest"]["run"].strip()
        == 'uv run --group dev python tests/remote_gate.py shard "$SHARD" 4'
    )
    assert job["env"]["SHARD"] == "${{ matrix.shard }}"


# 575: what a finished run reports of its check's own time


def _check_lines(out: str) -> list[str]:
    return [line for line in out.splitlines() if line.startswith("SDLC-REMOTE-CHECK:")]


@pytest.mark.parametrize("run", ["passed", "red"])
def test_a_finished_run_reports_its_check_time(world, capsys, fake_time, run) -> None:
    """575 R7: after a verdict of 0 or 1 the helper prints `SDLC-REMOTE-CHECK: <seconds>` once,
    the longest job's span from its first gate step's `startedAt` to its last one's
    `completedAt`, to one decimal; a red run's last line is still its run number."""
    _plan(world, view=[{"out": {"passed": PASSED_RUN, "red": RED_RUN}[run]}])
    code, out = _gate(world, capsys)
    assert code == (0 if run == "passed" else 1), out
    assert _check_lines(out) == ["SDLC-REMOTE-CHECK: 230.0"], out
    assert str(RUN) in out.splitlines()[-1], out
    longer = _job(3)
    longer["steps"][-3]["completedAt"] = "2026-12-25T10:05:00.5Z"
    jobs = [_job(1), _job(2), longer, _job(4)]
    assert remote_gate.check_seconds(_run(jobs)) == 290.5


def _without(field: str, value: object) -> dict:
    """The passing run, its second job's first gate step's `field` set to `value`."""
    jobs = [_job(n) for n in (1, 2, 3, 4)]
    first = next(s for s in jobs[1]["steps"] if s["name"] in remote_gate.GATE_STEPS)
    first[field] = value
    return _run(jobs)


@pytest.mark.parametrize("how", ["missing", "empty", "bad time", "no gate steps", "fallback"])
def test_no_check_time_without_step_times_or_on_a_fallback(world, capsys, fake_time, how) -> None:
    """575 R7: no line when a gate step's time is missing or won't parse, nor when a job has no
    gate step to time (a red run whose other job never reached one), nor on a 75."""
    no_gates = [_job(1, "pytest"), _job(2), _job(3), _job(4)]
    no_gates[1]["steps"] = [s for s in no_gates[1]["steps"]
                            if s["name"] not in remote_gate.GATE_STEPS]  # fmt: skip
    run, code = {
        "missing": (_without("startedAt", None), 0),
        "empty": (_without("startedAt", ""), 0),
        "bad time": (_without("startedAt", "yesterday"), 0),
        "no gate steps": (_run(no_gates), 1),
        "fallback": (_run([_job(n) for n in (1, 2, 3, 4)], conclusion="cancelled"), 75),
    }[how]
    if how != "fallback":
        assert remote_gate.check_seconds(run) is None, how
    _plan(world, view=[{"out": run}])
    got, out = _gate(world, capsys)
    assert got == code and _check_lines(out) == [], (how, got, out)


def _malformed(how: str) -> dict:
    """The passing run with its second job, or that job's steps, given the shape `how` names."""
    jobs = [_job(n) for n in (1, 2, 3, 4)]
    if how == "job not a dict":
        jobs[1] = "gate (2)"
    elif how == "step not a dict":
        jobs[1]["steps"].insert(0, ["Set up job"])
    elif how == "steps not a list":
        jobs[1]["steps"] = 7
    else:  # an aware start, a naive end
        last = [s for s in jobs[1]["steps"] if s["name"] in remote_gate.GATE_STEPS][-1]
        last["completedAt"] = "2026-12-25T10:04:00"
    return _run(jobs, conclusion="success")


@pytest.mark.parametrize(
    "how", ["job not a dict", "step not a dict", "steps not a list", "aware and naive"]
)
def test_a_malformed_run_has_no_check_time(world, capsys, fake_time, how) -> None:
    """588 (nit 2026-12-26-1): a `jobs` entry that isn't a dict, a step that isn't one, steps that
    aren't a list, or an aware time beside a naive one gives no check time rather than raising.
    The run's own reading already falls back on the first three; the last reaches a verdict, which
    stands."""
    run = _malformed(how)
    assert remote_gate.check_seconds(run) is None, how
    if how != "aware and naive":
        return
    _plan(world, view=[{"out": run}])
    got, out = _gate(world, capsys)
    assert got == 0 and _check_lines(out) == [], (how, got, out)


# 602: the forecast of the gate mirror's Actions budget

OWNER = MIRROR.split("/", 1)[0]
NOW_602 = remote_gate.dt.datetime(2026, 1, 27, 12, tzinfo=remote_gate.dt.UTC)


def _billing(budget: float = 30, net: float = 12, through: str | None = "2026-01-27",
             day_gross: float = 10) -> dict:  # fmt: skip
    return {"budget": budget, "net": net, "through": through, "day_gross": day_gross}


def _rows(*spans: tuple[str, int]) -> list[dict]:
    """Billed-minutes rows, each `(at, minutes)`."""
    return [{"at": at, "minutes": minutes} for at, minutes in spans]


# R2's worked example: 1000 own minutes since the report's newest day began (2026-01-27), and
# 1000 more the day before but within 24 hours of `now`, 2000 in the last 24 hours.
EXAMPLE_ROWS = _rows(("2026-01-26T13:00:00Z", 1000), ("2026-01-27T06:00:00Z", 1000))


# Two days before the reset, the report through that day, 12 a day burned: 30 left runs out
# after the reset, 18 before it.
LATE_602 = remote_gate.dt.datetime(2026, 1, 30, tzinfo=remote_gate.dt.UTC)
LATE_DAY = "2026-01-30"
LATE_ROWS = _rows(("2026-01-29T06:00:00Z", 2000))


@pytest.mark.portable
@pytest.mark.parametrize(
    ("case", "billing", "rows", "at", "warns"),
    [
        # 2.5 days left, within `WARN_DAYS`, but the month resets in 2.
        ("lasts past the reset", _billing(budget=42, through=LATE_DAY), LATE_ROWS, LATE_602, False),
        # 3.5 days left, running out on 2026-01-31, before the reset.
        ("more than WARN_DAYS away", _billing(budget=60), EXAMPLE_ROWS, NOW_602, False),
        ("no burn", _billing(day_gross=0), [], NOW_602, False),
        ("no billing", None, EXAMPLE_ROWS, NOW_602, False),
        ("within the days, before the reset", _billing(), EXAMPLE_ROWS, NOW_602, True),
        (
            "one day before the reset",
            _billing(budget=30, through=LATE_DAY),
            LATE_ROWS,
            LATE_602,
            True,
        ),
        ("spent", _billing(net=31), EXAMPLE_ROWS, NOW_602, True),
        ("spent with no burn", _billing(net=31, day_gross=0), [], NOW_602, True),
    ],
)
def test_forecast_warns_only_within_the_days_before_the_reset(
    case, billing, rows, at, warns
) -> None:
    """602 R1: the forecast warns when the budget runs out within `WARN_DAYS` and before the
    month's reset, or is spent; never when it lasts past the reset, runs out further off, burns
    nothing, or there is no billing to read."""
    said = remote_gate.forecast(billing, rows, at)
    assert (said is not None) is warns, (case, said)


@pytest.mark.portable
def test_forecast_figures() -> None:
    """602 R2: budget 30, net 12, 1000 own minutes since the newest day began, 2000 in the last
    24 hours, the newest complete day at 10, at 2026-01-27T12:00Z: 12 left at 12 a day, so it
    runs out on 2026-01-28, and raising it by 42 carries it to 2026-02-01."""
    got = remote_gate.figures(_billing(), EXAMPLE_ROWS, NOW_602)
    assert (got["left"], got["rate"], got["days"]) == (12, 12, 1), got
    assert got["runs_out"] == "2026-01-28" and got["reset"] == "2026-02-01", got
    assert got["raise"] == 42, got
    said = remote_gate.forecast(_billing(), EXAMPLE_ROWS, NOW_602)
    assert said == (
        "SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.0 days, on "
        "2026-01-28, before the month resets on 2026-02-01: raising it by $42 would carry it there"
    ), said
    # The report's day running past the rate the gates' own minutes give sets the rate instead.
    assert remote_gate.figures(_billing(day_gross=15), EXAMPLE_ROWS, NOW_602)["rate"] == 15


def _billed_here(w: SimpleNamespace) -> Path:
    return w.repo / ".git" / remote_gate.BILLED_FILE


def _billed(w: SimpleNamespace) -> list[dict]:
    path = _billed_here(w)
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def _said(out: str) -> str:
    """What `run` printed, its gate id, which is fresh each run, made one."""
    return re.sub(r"\d{8}T\d{6}Z-[0-9a-f]{8}", "<id>", out)


@pytest.mark.parametrize("outcome", ["pass", "red", "fallback"])
def test_a_finished_run_logs_its_billed_minutes(world, capsys, fake_time, outcome) -> None:
    """602 R4: every run `poll()` reads as completed, whatever its verdict, appends one row to
    `BILLED_FILE`: its jobs' spans, each rounded up to a whole minute, a job without both times
    counting nothing; rows older than `BILLED_KEEP` days go when it is written."""
    jobs = [_job(1), _job(2, "pytest" if outcome == "red" else None), _job(3), _job(4)]
    jobs[3]["completedAt"] = "2026-12-25T10:20:10Z"  # 20 minutes to the second
    unstarted = _job(5, startedAt=None)
    view = _run([*jobs, unstarted], conclusion="cancelled" if outcome == "fallback" else None)
    old = remote_gate.now() - remote_gate.dt.timedelta(days=remote_gate.BILLED_KEEP + 1)
    recent = remote_gate.now() - remote_gate.dt.timedelta(days=remote_gate.BILLED_KEEP - 1)
    kept = [{"at": old.isoformat(), "minutes": 7}, {"at": recent.isoformat(), "minutes": 9}]
    _billed_here(world).write_text("".join(json.dumps(r) + "\n" for r in kept), encoding="utf-8")
    _plan(world, view=[{"out": view}])
    code, out = _gate(world, capsys)
    assert code == {"pass": 0, "red": 1, "fallback": 75}[outcome], out
    rows = _billed(world)
    assert rows[:-1] == kept[1:], rows
    # Three jobs of 4 min 20 s, each 5, and one of 20 minutes exactly.
    assert rows[-1]["minutes"] == 3 * 5 + 20, rows
    at = remote_gate.dt.datetime.fromisoformat(rows[-1]["at"])
    assert abs((remote_gate.now() - at).total_seconds()) < 60, rows


@pytest.mark.parametrize("how", ["minutes raise", "write fails"])
def test_logging_minutes_never_changes_a_gate(world, capsys, fake_time, monkeypatch, how) -> None:
    """602 R4: a log that can't be written leaves the file as it was, prints nothing and changes
    no exit."""
    path = _billed_here(world)
    path.write_text(json.dumps({"at": remote_gate.now().isoformat(), "minutes": 3}) + "\n",
                    encoding="utf-8")  # fmt: skip
    before = path.read_bytes()
    _plan(world, view=[{"out": RED_RUN}])
    code, plain = _gate(world, capsys)
    path.write_bytes(before)

    def raises(*args, **kwargs):
        raise OSError("no room")

    if how == "minutes raise":
        monkeypatch.setattr(remote_gate, "billed_minutes", raises)
    else:
        monkeypatch.setattr(remote_gate.os, "replace", raises)
    got, out = _gate(world, capsys)
    assert (got, _said(out)) == (code, _said(plain)) == (1, _said(plain)), out
    assert path.read_bytes() == before
    assert not list(path.parent.glob(f"{remote_gate.BILLED_FILE}*.tmp"))


# The billing replies, in the shape one real reply of each endpoint had, every name replaced and
# every figure made up (602 R8).
def _budget(amount: object = 30, product: object = "actions", key: str = "budget_product_sku",
            scope: str = "organization", stop: bool = True) -> dict:  # fmt: skip
    return {
        "id": "00000000-0000-0000-0000-000000000001", "budget_type": "ProductPricing",
        key: product, "budget_scope": scope, "budget_amount": amount,
        "prevent_further_usage": stop, "budget_entity_name": OWNER,
        "budget_alerting": {"will_alert": False, "alert_recipients": [OWNER]},
    }  # fmt: skip


def _budgets(*budgets: dict) -> dict:
    return {"budgets": list(budgets), "has_next_page": False, "total_count": len(budgets)}


def _item(date: str, gross: object, net: object, product: object = "actions",
          sku: str = "Actions Linux") -> dict:  # fmt: skip
    return {
        "date": date, "product": product, "sku": sku, "quantity": 100.0, "unitType": "Minutes",
        "pricePerUnit": 0.006, "grossAmount": gross, "discountAmount": 0.0, "netAmount": net,
        "organizationName": OWNER, "repositoryName": MIRROR,
    }  # fmt: skip


def _usage(*items: dict) -> dict:
    return {"usageItems": list(items)}


# Net 6 over three days, the newest 2026-12-25, the newest complete day 2026-12-24 at 4 gross;
# one item of another product.
USAGE_ITEMS = [
    _item("2026-12-23T00:00:00Z", 2, 0),
    _item("2026-12-24T00:00:32Z", 3, 1),
    _item("2026-12-24T07:39:23Z", 1, 1, sku="Actions Windows"),
    _item("2026-12-25T00:00:00Z", 4, 4),
    _item("2026-12-25T00:00:00Z", 9, 9, product="git_lfs", sku="Git LFS storage"),
]
READ = {"budget": 30.0, "net": 6.0, "through": "2026-12-25", "day_gross": 4.0}


def _with(index: int, **fields: object) -> dict:
    items = [dict(item) for item in USAGE_ITEMS]
    items[index].update(fields)
    return _usage(*items)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("shape", "budgets", "usage", "read"),
    [
        ("sku", _budgets(_budget()), _usage(*USAGE_ITEMS), READ),
        ("sku malformed", _budgets(_budget(product=7)), _usage(*USAGE_ITEMS), None),
        ("skus", _budgets(_budget(product=["actions"], key="budget_product_skus")),
         _usage(*USAGE_ITEMS), READ),
        ("skus malformed", _budgets(_budget(product={"a": 1}, key="budget_product_skus")),
         _usage(*USAGE_ITEMS), None),
        ("float amounts", _budgets(_budget(30.0)), _with(3, grossAmount=4.0, netAmount=4.0), READ),
        ("amount malformed", _budgets(_budget("30")), _usage(*USAGE_ITEMS), None),
        ("product case", _budgets(_budget(product="Actions")), _with(3, product="Actions"), READ),
        ("product malformed", _budgets(_budget()), _with(0, product=None), None),
        ("other products ignored", _budgets(_budget(), _budget(5, product="packages")),
         _with(4, netAmount="lots"), READ),
        ("actions net malformed", _budgets(_budget()), _with(3, netAmount="4"), None),
        ("org budgets only, the smallest",
         _budgets(_budget(5, scope="repository"), _budget(40), _budget(30), _budget(1, stop=False)),
         _usage(*USAGE_ITEMS), READ),
        ("a budget not an object", _budgets(_budget(), "actions"), _usage(*USAGE_ITEMS), None),
        ("no budget that stops usage", _budgets(_budget(stop=False)), _usage(*USAGE_ITEMS), None),
        ("date malformed", _budgets(_budget()), _with(1, date="yesterday"), None),
        ("no usage yet", _budgets(_budget()), _usage(), {**READ, "net": 0.0, "through": None,
                                                         "day_gross": 0.0}),
        ("usage not a list", _budgets(_budget()), {"usageItems": {}}, None),
    ],
)  # fmt: skip
def test_billing_readers_take_each_shape(shape, budgets, usage, read) -> None:
    """602 R8: the readers take a budget's product as `budget_product_sku` or
    `budget_product_skus`, amounts as ints or floats and `product` in any case; they skip other
    products and count only organization budgets that stop usage, the smallest; a malformed entry
    they would count, or one they can't place, reads as no billing."""
    assert remote_gate.parse_billing(budgets, usage) == read, shape


@pytest.mark.portable
def test_the_warning_is_fixed_words_and_figures() -> None:
    """602 R3: every warning the forecast gives, read from replies naming an owner and a mirror,
    is one of the two fixed lines, its figures alone changing, and names neither."""
    billing = remote_gate.parse_billing(_budgets(_budget(30)), _usage(*USAGE_ITEMS))
    assert billing is not None
    said = set()
    start = remote_gate.dt.datetime(2026, 12, 25, 6, tzinfo=remote_gate.dt.UTC)
    for hours in range(0, 7 * 24, 7):
        at = start + remote_gate.dt.timedelta(hours=hours)
        for minutes in (0, 500, 1000, 3000, 9000):
            rows = _rows(((at - remote_gate.dt.timedelta(hours=2)).isoformat(), minutes))
            for net in (0, 6, 20, 29.5, 31):
                said.add(remote_gate.forecast({**billing, "net": net}, rows, at))
    said.discard(None)
    kinds = {"spent" if "is spent" in s else "soon" for s in said}
    assert kinds == {"spent", "soon"}, said
    for line in said:
        assert remote_gate.WARN_SHAPE.match(line), line
        assert OWNER not in line and "gate-mirror" not in line and MIRROR not in line, line


def _billing_calls(w: SimpleNamespace) -> list[list[str]]:
    return [c for c in _gh_calls(w) if any("billing" in a for a in c)]


def _billing_world(w: SimpleNamespace, budget: float = 30, net: float = 29.5) -> None:
    """The stand-in `gh` answering the two billing reads with a budget that warns: 30, with 29.5
    of it spent and the newest complete day at 4."""
    _plan(w, budgets=[{"out": _budgets(_budget(budget))}],
          usage=[{"out": _usage(_item("2026-12-24T00:00:00Z", 4, 0),
                                _item("2026-12-25T00:00:00Z", 1, net))}])  # fmt: skip
    (w.repo / ".git" / remote_gate.BILLING_FILE).unlink(missing_ok=True)


@pytest.mark.parametrize(
    "cache", ["fresh figures", "fresh failure", "stale", "a new month", "another owner"]
)
def test_a_fresh_billing_cache_makes_no_call(world, cache) -> None:
    """602 R5: a cache under a day old, for the mirror's owner and the month now, makes no `gh`
    call, whether it holds figures that warn of nothing or a failure; a stale one, one of another
    month or another owner reads both endpoints, each `--hostname github.com`, the usage for the
    UTC year and month, and rewrites the cache, rechecked once while it warns (655)."""
    _billing_world(world, net=33)
    at = remote_gate.now()
    if cache == "fresh figures":
        _billing_cache(world, READ, at - remote_gate.dt.timedelta(hours=23))
    elif cache == "fresh failure":
        _billing_cache(world, None, at - remote_gate.dt.timedelta(hours=23))
    elif cache == "stale":
        _billing_cache(world, READ, at - remote_gate.dt.timedelta(hours=25))
    elif cache == "a new month":
        last = at.replace(day=1) - remote_gate.dt.timedelta(days=1)
        _billing_cache(world, READ, at - remote_gate.dt.timedelta(minutes=5),
                       month=last.strftime("%Y-%m"))  # fmt: skip
    else:
        _billing_cache(world, READ, owner="another-owner")
    remote_gate.budget_warning(world.repo, world.env)
    calls = _billing_calls(world)
    if cache.startswith("fresh"):
        assert calls == [], calls
        return
    assert calls == [
        ["api", f"organizations/{OWNER}/settings/billing/budgets", "--hostname", "github.com"],
        ["api", f"organizations/{OWNER}/settings/billing/usage?year={at.year}&month={at.month}",
         "--hostname", "github.com"],
    ], calls  # fmt: skip
    kept = json.loads((world.repo / ".git" / remote_gate.BILLING_FILE).read_text("utf-8"))
    assert (kept["owner"], kept["month"]) == (OWNER, at.strftime("%Y-%m")), kept
    assert kept["billing"]["budget"] == 30, kept
    remote_gate.budget_warning(world.repo, world.env)
    assert len(_billing_calls(world)) == 4, "the rewritten cache warns, so it is rechecked (655)"
    remote_gate.budget_warning(world.repo, world.env)
    assert len(_billing_calls(world)) == 4, "the rechecked cache is fresh"


SPENT = {"budget": 30, "net": 31, "through": None, "day_gross": 4}


@pytest.mark.parametrize("live", ["raised", "still spent", "failed"])
def test_a_fresh_cache_that_warns_reads_again(world, monkeypatch, live) -> None:
    """655: a fresh cache whose figures warn is read again once, and the warning, or none, is
    the new read's alone, which the cache then holds: a raised budget warns of nothing, a budget
    still spent warns from the new figures, and a failed read warns of nothing and is kept as a
    failure. Either way the next gate within the day makes no call."""
    at = remote_gate.dt.datetime(2026, 12, 28, 12, tzinfo=remote_gate.dt.UTC)
    monkeypatch.setattr(remote_gate, "now", lambda: at)
    _billing_world(world, budget=100 if live == "raised" else 30, net=33)
    if live == "failed":
        _plan(world, budgets=[{"code": 1, "err": "HTTP 403"}])
    _billing_cache(world, SPENT, at - remote_gate.dt.timedelta(hours=1))
    assert remote_gate.forecast(SPENT, [], at), "the cache warns"
    warning = remote_gate.budget_warning(world.repo, world.env)
    kept = json.loads((world.repo / ".git" / remote_gate.BILLING_FILE).read_text("utf-8"))
    assert kept["at"] == at.isoformat(), "the cache is rewritten"
    if live == "raised":
        assert warning is None
        assert kept["billing"]["budget"] == 100, kept
    elif live == "still spent":
        assert warning == remote_gate.forecast(kept["billing"], [], at), warning
        assert warning != remote_gate.forecast(SPENT, [], at), "from the new figures"
    else:
        assert warning is None and kept["billing"] is None, kept
    calls = len(_billing_calls(world))
    assert calls == (1 if live == "failed" else 2), calls
    later = at + remote_gate.dt.timedelta(hours=remote_gate.BILLING_FRESH / 3600 - 1)
    monkeypatch.setattr(remote_gate, "now", lambda: later)
    assert remote_gate.budget_warning(world.repo, world.env) == (
        warning and remote_gate.forecast(kept["billing"], [], later)
    )
    assert len(_billing_calls(world)) == calls, "no second read within the day"


WRITES = ("--method", "-X", "-f", "-F", "--field", "--raw-field", "--input")


def test_the_billing_read_never_writes(world, capsys, fake_time) -> None:
    """602 R6: every billing call, from `run` and from `budget --fresh`, is a `gh api` GET: no
    method, field or input; no other call names a billing path."""
    _billing_world(world)
    code, out = _gate(world, capsys)
    assert code == 0, out
    assert remote_gate.budget(world.repo, world.env, fresh=True) == 0
    calls = _billing_calls(world)
    assert len(calls) == 4, calls
    for call in calls:
        assert call[0] == "api" and "/settings/billing/" in call[1], call
        assert not set(call) & set(WRITES), call
        assert not any(a.startswith(("--method=", "-X", "--field=", "--raw-field=")) for a in call)


@pytest.mark.parametrize(
    "how",
    ["403", "404", "410", "not json", "no fields", "timeout", "no budget that stops usage",
     "forecast raises"],
)  # fmt: skip
def test_a_failed_billing_read_changes_nothing(world, capsys, fake_time, monkeypatch, how) -> None:
    """602 R7: a `gh` that exits non-zero, a reply that isn't JSON or lacks its fields, a call
    that times out, no Actions budget that stops usage, or a forecast that raises: no warning, and
    the exit and every line as a run with no billing to read prints."""
    _plan(world, view=[{"out": RED_RUN}])
    code, plain = _gate(world, capsys)
    _billing_world(world)
    failed = {"code": 1, "err": f"gh: HTTP {how}: billing of {OWNER} {MIRROR}\n"}
    answers = {
        "403": {"budgets": [failed]},
        "404": {"budgets": [failed]},
        "410": {"usage": [failed]},
        "not json": {"usage": [{"out": "<html>busy</html>"}]},
        "no fields": {"budgets": [{"out": {"total_count": 1}}]},
        "timeout": {"usage": [{"sleep": 5}]},
        "no budget that stops usage": {"budgets": [{"out": _budgets(_budget(stop=False))}]},
        "forecast raises": {},
    }[how]
    plan = json.loads(world.plan.read_text(encoding="utf-8"))
    world.plan.write_text(json.dumps(plan | answers | {"view": [{"out": RED_RUN}]}))
    if how == "timeout":
        monkeypatch.setattr(remote_gate, "BILLING_TIMEOUT", 0.5)
    if how == "forecast raises":

        def raises(*args):
            raise ZeroDivisionError("a bug")

        monkeypatch.setattr(remote_gate, "forecast", raises)
    got, out = _gate(world, capsys)
    assert _billing_calls(world), "the billing was read"
    assert remote_gate.WARN_LINE not in out, out
    assert (got, _said(out)) == (code, _said(plain)) == (1, _said(plain)), out


@pytest.mark.parametrize("outcome", ["pass", "red", "fallback"])
def test_run_prints_the_warning_first_on_every_exit(world, capsys, fake_time, outcome) -> None:
    """602 R9: with a cache that warns, already rechecked (655), `run` prints the warning once, as
    its first line, before the push, on a 0, a 1 and a 75 alike; a red run's last line is still
    its run number."""
    _billing_cache(world, SPENT, rechecked=True)
    view = {"pass": PASSED_RUN, "red": RED_RUN,
            "fallback": _run([_job(1, "Run uv sync --group dev")])}[outcome]  # fmt: skip
    _plan(world, view=[{"out": view}])
    code, out = _gate(world, capsys)
    assert code == {"pass": 0, "red": 1, "fallback": 75}[outcome], out
    lines = out.splitlines()
    assert remote_gate.WARN_SHAPE.match(lines[0]), lines
    assert [ln for ln in lines if remote_gate.WARN_LINE in ln] == lines[:1], lines
    assert lines[1].startswith("Pushed the scratch commit"), lines
    if outcome == "red":
        assert str(RUN) in lines[-1], lines
    assert _billing_calls(world) == []


def test_budget_prints_the_figures_and_fresh_rereads(world, capsys, monkeypatch) -> None:
    """602 R10: `budget` prints what's left, the rate a day, the run-out and reset dates and
    whether a gate would warn, through the cache, naming no owner or mirror, exit 0; `--fresh`
    reads again and rewrites the cache, so a raised budget clears the warning at once; with no
    figures it exits 75."""
    monkeypatch.chdir(world.repo)
    monkeypatch.setattr(remote_gate.os, "environ", world.env)
    at = remote_gate.dt.datetime(2026, 12, 15, 12, tzinfo=remote_gate.dt.UTC)
    monkeypatch.setattr(remote_gate, "now", lambda: at)
    _billing_world(world)
    assert remote_gate.main(["budget"]) == 0
    out = capsys.readouterr().out
    assert "warn: yes" in out and "left: $0.50" in out and "rate a day: $4.00" in out, out
    assert "resets: 2027-01-01" in out and "runs out: 2026-12-15" in out, out
    assert OWNER not in out and "gate-mirror" not in out, out
    assert len(_billing_calls(world)) == 2
    _billing_world(world, budget=1000)
    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4},
                   rechecked=True)  # fmt: skip
    assert remote_gate.main(["budget"]) == 0
    assert "warn: yes" in capsys.readouterr().out, "through a rechecked cache"
    assert len(_billing_calls(world)) == 2
    assert remote_gate.main(["budget", "--fresh"]) == 0
    assert "warn: no" in capsys.readouterr().out
    assert len(_billing_calls(world)) == 4
    assert remote_gate.budget_warning(world.repo, world.env) is None, "the cache was rewritten"
    _plan(world, budgets=[{"code": 1, "err": "HTTP 403"}])
    assert remote_gate.main(["budget", "--fresh"]) == 75
    said = capsys.readouterr()
    assert "warn" not in said.out and OWNER not in said.out + said.err, said
    assert remote_gate.main(["budget", "--now"]) == 2
    assert "budget [--fresh]" in capsys.readouterr().err
