"""One driver for a landing train, as the land skill took its steps before `train --run`: each
reading's step done by the command it names, in process, agents stood in for by files.

It takes the `factory` module as an argument, since each test file loads `factory.py` by path
under a name of its own. The train's test files and the landing's both drive trains with it
(147 R15), so a test can stand in a reply by a callback at the step that asks for it; the loop's
own steps also run in-process there (`tests/in_process.py`, 349), but for the boundary set.

It also holds the stand-in `claude` the loop's tests put on `PATH` (`fake_claude()`), which
answers each agent by its name and the change whose worktree it runs in.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from factory_helpers import _recorded


def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    capsys.readouterr()
    code = fn(*args, **kwargs)
    return code, json.loads(capsys.readouterr().out)


def ask_first(factory, root: Path, capsys, names: list[str]) -> None:
    """The land skill's Step 2, `land-check --asking` over `names`, as the person's session runs
    it before a `--by person` begin: the record of what it showed, its checks' hashes included
    (764)."""
    held = os.environ.pop(factory.AGENT_SESSION_ENV, None)
    try:
        code, out = _run(capsys, factory.landing.cmd_land_check, root, names, asking=True)
    finally:
        if held is not None:
            os.environ[factory.AGENT_SESSION_ENV] = held
    assert code == 0 and not out.get("refusals"), out
    if out.get("clear"):
        asked_about(factory, root, names)


def asked_about(factory, root: Path, names: list[str]) -> None:
    """The landing's record (`LAND_SHOWN`) of a question that asked about `names`, written
    directly (835): a clear batch's question is never asked, so `land-check --asking` records
    none, and a test that begins `--by person` on one needs it. Each ready change named gets a
    plain entry with its checks' hash, and a name no ready change answers to is in the batch as
    given; the record's other entries stay. A record whose batch
    already covers `names` is left as it is, unless a train already began on it (843): a new
    question is then recorded, as the person would be asked again."""
    where = factory._slot_dir(root)
    record = factory.landing.read_shown(root)[0] or {}
    if not factory.train.uncovered(record, names) and not factory.train.shown_used(record):
        return
    changes = dict(record.get("changes") or {})
    batch = []
    for r in factory.parking.ready(root, paths=False):
        if not any(factory.names_change(r["change"], n) for n in names):
            continue
        tree = Path(r["worktree"])
        sha = factory.landing.checks_sha(tree / factory.work_rel(tree) / r["change"])
        changes[r["change"]] = {"asked": "2027-01-01T10:00:00Z", "lines": [r["change"]],
                                "checks_sha": sha}  # fmt: skip
        batch.append(r["change"])
    batch += [n for n in names if not any(factory.names_change(c, n) for c in batch)]
    shown = {"asked": "2027-01-01T10:00:00Z", "batch": batch, "changes": changes}
    (where / factory.landing.LAND_SHOWN).write_text(json.dumps(shown), encoding="utf-8")


def folder_of(tree: Path) -> Path:
    return tree / ".sdlc" / "work" / tree.name


def verdict(factory, role: str, says: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    """A reviewer's reply: its verdict, its changes, and `## Evidence` for a role that runs the
    change."""
    lines = [f"VERDICT: {says}", *(f"- CHANGE: {c}" for c in changes)]
    evidence = (
        "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""
    )
    return "\n".join(lines) + "\n" + evidence


def verified(factory, folder: Path, n: int, kept=(), dropped=()) -> None:
    """The arbiter's answers, each `<role>: <change>` as the reviewer asked it."""
    lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c}" for c in dropped]
    (folder / "reviews" / f"land-{n}" / factory.run_records.VERIFIED).write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )


def asked(found: dict) -> list[str]:
    """Every change a landing round's reviewers asked for, as `<role>: <change>`."""
    return [
        f"{role}: {c}" for role, r in found["reviews"].items()
        if r["verdict"] == "CHANGES" for c in r["changes"]
    ]  # fmt: skip


def drive_train(
    factory,
    root: Path,
    capsys,
    begin: list[Path] | None = None,
    by: str = "auto",
    resolve=None,
    review=None,
    arbitrate=None,
    mend=None,
    reask=None,
    checks=None,
    strict: bool = False,
    limit: int = 80,
    until=None,
    builder=None,
    patch_review=None,
    patch_arbitrate=None,
    marshal=None,
) -> list[dict]:
    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    one over those worktrees' changes `by` auto or person, unless one is under way, by the person
    once the question is asked (`ask_first()`).
    `resolve(tree, files)` writes a resolution, unless the reading says it was `replayed` or
    `retried`;
    `review(folder, n, role)` a verdict (PASS by default); `arbitrate(folder, verdict)` the
    arbiter's answer (every change dropped by default);
    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
    fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
    `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
    HARMLESS` by default). A patch round the train opens (581) runs as the loop runs it:
    `builder(tree, folder, k, reading)` stands in for the builder at `patch-build` and `patch-fix`
    (it edits the worktree, and returns the report's text, `Patched.` with its evidence when it
    returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
    default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
    verdict)` for its arbiter (every change dropped by default). A pair's upper round (614) takes
    its step, under the reading's `with`, right after the lower's, and `patch-aside` runs `train
    --aside`. `marshal(reading)` is the
    marshal's reply to the call a reading names (596), filed where `agent --task marshal` files it
    and vouched as it vouches it (`RULING: CONTINUE` by default; None files no reply, as a session
    that failed). A `commit` runs what the reading
    says comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
    `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    every reading, an `eject`'s with what `--eject` printed as `did`."""
    if begin is not None and factory.read_train(root) is None:
        if by == "person":
            ask_first(factory, root, capsys, [t.name for t in begin])
        code, out = _run(
            capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
        )
        assert code == 0 and out["state"] == "begun", out
    readings: list[dict] = []
    for _ in range(limit):
        code, out = _run(capsys, factory.train.cmd_train, root)
        readings.append(out)
        nxt = out.get("next")
        if until is not None and until(out):
            return readings
        if nxt in (None, "done"):
            return readings
        if nxt == "stop":
            assert not strict, out
            code, stopped = _run(capsys, factory.train.cmd_train, root, stop=True)
            assert code == 0, stopped
            readings.append(stopped)
            return readings
        tree, num = Path(out["worktree"]), out["change"].split("-")[0]
        folder = folder_of(tree)
        if nxt == "commit":
            for first in out["before"]:
                assert _run(capsys, getattr(factory, f"cmd_{first}"), tree, num)[0] == 0
            code, done = _run(capsys, factory.landing.cmd_land, tree, num, out["by"])
            assert code == 0, done
        elif nxt == "stack":
            code, done = _run(capsys, factory.train.cmd_resolve, tree, num, False, onto=out["onto"])
            states = ("current", "stacked") if strict else ("current", "stacked", "conflict")
            assert code == 0 and done["state"] in states, done
        elif nxt == "resolve":
            # A replayed resolution (289 R6) is already written, and a retried `--continue` (400
            # R8) has its cause removed in the same rebase: only `--continue` runs, as the loop
            # skips the resolver for both (`landing.py`'s `_run_plan()`, 502 R18).
            if not (out.get("replayed") or out.get("retried")):
                assert resolve is not None, out
                resolve(tree, out["files"])
            code, done = _run(capsys, factory.train.cmd_resolve, tree, num, True)
            assert code == 0, done
        elif nxt == "gate":
            code, done = _run(capsys, factory.cmd_gate, tree, num, True)
            assert not strict or done["verdict"] == "PASS", done
        elif nxt == "eject":
            code, done = _run(capsys, factory.train.cmd_train, root, eject=out["change"])
            assert code == 0, done
            out["did"] = done
        elif nxt == "build":
            code, done = _run(capsys, factory.cmd_gate, tree, num, True, build=True)
            assert not strict or done["verdict"] == "PASS", done
        elif nxt == "accept":
            code, done = _run(capsys, factory.cmd_accept, tree, num)
            assert not strict or code == 0, done
        elif nxt == "checks":
            n = factory.land_round(folder) or 1
            if checks is not None:
                reply = checks(folder, n)
            else:
                reply = "CHECKS: HARMLESS\n\nEach changed command only reads.\n"
            judged = factory.landing.checks_sha(folder)[:16]
            path = factory.land_checks_path(folder, n)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(f"Judged: {judged}\n\n{reply}", encoding="utf-8")
        elif nxt == "review":
            n = out["verdict"]["round"]
            for role in out["verdict"]["missing"]:
                if review is not None:
                    review(folder, n, role)
                else:
                    reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                    reply.write_text(verdict(factory, role), encoding="utf-8")
                    _recorded(reply)
        elif nxt == "arbitrate":
            if arbitrate is not None:
                arbitrate(folder, out["verdict"])
            else:
                verified(factory, folder, out["verdict"]["round"], dropped=asked(out["verdict"]))
        elif nxt == "mend":
            n = out["verdict"]["round"]
            for role in out["verdict"]["mend"]:
                if mend is not None:
                    mend(folder, n, role)
                else:
                    reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                    reply.write_text(verdict(factory, role), encoding="utf-8")
                    _recorded(reply)
                with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                    f.write(f"{role} land-{n}\n")
        elif nxt == "reask":
            n = out["verdict"]["round"]
            for role in out["verdict"]["reask"]:
                again = reask or mend
                if again is not None:
                    again(folder, n, role)
                else:
                    reply = folder / "reviews" / f"land-{n}" / f"{role}.md"
                    reply.write_text(verdict(factory, role), encoding="utf-8")
                    _recorded(reply)
                with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                    f.write(f"{role} land-{n} reask\n")
        elif nxt == "close":
            code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
            assert code == 0, done
            assert not strict or "merge" in done.get("done", []) or done.get("state") == "moved"
        elif nxt == "wait":
            # A proposed change's pull request read once (555 R10): GitHub's merge is the test's.
            code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
            assert code == 0, done
        elif nxt == "finish":
            # A landed change's close run again (792), which runs close from the main checkout.
            code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
            assert code == 0, done
        elif nxt == "marshal":
            text = marshal(out) if marshal is not None else "RULING: CONTINUE\nWHY: as planned\n"
            if text is not None:
                file_ruling(factory, root, folder, out["reply"], text)
        elif nxt in ("patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                     "patch-mend", "patch-end"):  # fmt: skip
            _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)
            if isinstance(beside := out.get("with"), dict):
                # A pair's upper round, its step taken beside the lower's (614 R5).
                both = {**out, **beside, "with": None}
                _patch_step(factory, root, capsys, both, builder, patch_review, patch_arbitrate)
        elif nxt == "patch-aside":
            code, done = _run(capsys, factory.train.cmd_train, root, aside=out["change"])
            assert code == 0, done
            out["did"] = done
        else:
            raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")
    raise AssertionError(f"the train didn't finish in {limit} steps: {readings[-1]}")


def file_ruling(factory, root: Path, folder: Path, reply: str, text: str) -> Path:
    """The marshal's reply `text` filed at `reply` in change `folder`, vouched first, as `agent
    --task marshal` files it (596 R3)."""
    path = folder / reply
    tree = folder.parents[2]
    factory._vouch(tree, folder, path, text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:
    """One step of a patch round the train opened (581), as `RUN_STEPS` names its commands."""
    nxt, tree, num = out["next"], Path(out["worktree"]), out["change"].split("-")[0]
    folder = folder_of(tree)
    if nxt == "patch":
        code, done = _run(capsys, factory.train.cmd_train, root, patch=out["change"])
        assert code == 0, done
        out["did"] = done
        return
    k = out["round"]
    report = factory.patch_path(folder, k, "report")
    if nxt in ("patch-build", "patch-fix"):
        said = builder(tree, folder, k, out) if builder is not None else None
        said = said or "Patched.\n\n## Evidence\n\n$ true\nexit: 0\n"
        before = report.read_text(encoding="utf-8") + "\n" if report.is_file() else ""
        report.write_text(before + said, encoding="utf-8")
        _recorded(report)
        if nxt == "patch-fix":
            with factory.patch_path(folder, k, "fixes").open("a", encoding="utf-8") as f:
                f.write(f"fix-{factory.patch_round.patch_fixes(folder, k) + 1}\n")
    elif nxt == "patch-check":
        if out["gate"]:
            _run(capsys, factory.cmd_gate, tree, num, False, False, True)
        where = factory.patch_path(folder, k, "reviews")
        where.mkdir(parents=True, exist_ok=True)
        read = factory.patch_round.review_build(tree, folder)
        for role in out["roles"]:
            reply = where / f"{role}.md"
            if review is not None:
                review(folder, k, role)
            else:
                reply.write_text(verdict(factory, role), encoding="utf-8")
            _recorded(reply)
            assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
    elif nxt == "patch-arbitrate":
        found = factory.patch_round.patch_verdicts(tree, folder, factory.load_config(tree)[0])
        reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
        if arbitrate is not None:
            arbitrate(folder, k, reviews)
        else:
            asked_ = [f"{role}: {c}" for role, r in reviews.items() for c in r["changes"]
                      if r["verdict"] == "CHANGES"]  # fmt: skip
            lines = [f"- DROPPED: {c}" for c in asked_]
            (factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED).write_text(
                "\n".join(lines) + "\n", encoding="utf-8"
            )
        # As `cmd_agent` records the arbiter's reply, for the build it weighed (581 R8).
        verified = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
        read = factory.patch_round.review_build(tree, folder)
        assert factory.patch_round.record_review_build(tree, folder, verified, read) is None
    elif nxt == "patch-mend":
        for role in out["roles"]:
            where = factory.patch_path(folder, k, "reviews")
            reply = {"builder": report, "arbiter": where / factory.run_records.VERIFIED}.get(
                role, where / f"{role}.md"
            )
            if role == "arbiter":
                # Its answers again (614 R12): every change asked dropped.
                found = factory.patch_round.patch_verdicts(
                    tree, folder, factory.load_config(tree)[0]
                )
                reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
                said = [f"- DROPPED: {r}: {c}" for r, v in reviews.items() for c in v["changes"]
                        if v["verdict"] == "CHANGES"]  # fmt: skip
                text = "\n".join(said) + "\n"
            elif role == "builder":
                text = "Patched.\n\n## Evidence\n\n$ true\nexit: 0\n"
            else:
                text = verdict(factory, role)
            reply.write_text(text, encoding="utf-8")
            _recorded(reply)
            if role != "builder":
                read = factory.patch_round.review_build(tree, folder)
                assert factory.patch_round.record_review_build(tree, folder, reply, read) is None
            with (folder / factory.run_records.MENDED).open("a", encoding="utf-8") as f:
                f.write(f"{role} patch-{k}\n")
    elif nxt == "patch-end":
        code, done = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
        assert code == 0, done
        code, done = _run(capsys, factory.landing.cmd_land_patched, tree, num)
        assert code == 0, done
        out["did"] = done
    else:
        raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")


# ---------------------------------------------------------------- a stand-in `claude` on PATH

FAKE_CLAUDE = """\
#!/usr/bin/env python3
import json, os, re, subprocess, sys, time
from pathlib import Path

# As a real session streams them (244): a Bash call for each command the reply cites with an
# `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.
def bash_calls(reply, tag):
    cmd, n = None, 0
    for line in reply.splitlines():
        s = line.strip()
        m = re.match(r"exit:\\s*(-?\\d+)", s)
        if s.startswith("$ "):
            cmd = s[2:]
        elif cmd is not None and m:
            code_, n, ident = int(m.group(1)), n + 1, f"toolu_{tag}_{n}"
            use = {"type": "tool_use", "id": ident, "name": "Bash", "input": {"command": cmd}}
            text = "ok" if code_ == 0 else f"Exit code {code_}\\nfailed"
            result = {"tool_use_id": ident, "type": "tool_result", "content": text,
                      "is_error": code_ != 0}
            print(json.dumps({"type": "assistant", "parent_tool_use_id": None,
                              "message": {"role": "assistant", "content": [use]}}))
            print(json.dumps({"type": "user", "parent_tool_use_id": None,
                              "message": {"role": "user", "content": [result]}}))
            cmd = None

argv = sys.argv[1:]
agent = argv[argv.index("--agent") + 1].split(":")[-1]
cwd = Path.cwd()
plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
start = time.time()
entry = plan.get(f"{cwd.name}:{agent}") or plan.get(agent) or {}
markers = [n for n in ("SDLC_FACTORY_AUTOPILOT_RUN", "SDLC_FACTORY_TRAIN_RUN") if n in os.environ]
log = Path(os.environ["TRAIN_AGENTS_LOG"])
lines = log.read_text(encoding="utf-8").splitlines() if log.exists() else []
calls = [json.loads(x) for x in lines]
again = entry.get("once") and any(c["agent"] == agent and c["change"] == cwd.name for c in calls)
if again:
    entry = {"reply": entry.get("then_reply")}
for path, text in (entry.get("write") or {}).items():
    (cwd / path).parent.mkdir(parents=True, exist_ok=True)
    (cwd / path).write_text(text, encoding="utf-8")
done = sum(c["agent"] == agent and c["change"] == cwd.name for c in calls)
if entry.get("replies"):
    entry = {**entry, "reply": entry["replies"][min(done, len(entry["replies"]) - 1)]}
if entry.get("block") and done + 1 >= entry.get("block_call", 1):
    flag = Path(entry["block"])
    if not flag.exists():
        flag.write_text("blocking\\n", encoding="utf-8")
        Path(entry["block"] + ".started").write_text("started\\n", encoding="utf-8")
        while True:
            time.sleep(0.2)
met = None
if entry.get("meet"):
    folder, count = Path(entry["meet"]["dir"]), entry["meet"]["count"]
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{cwd.name}-{agent}-{os.getpid()}").write_text("here\\n", encoding="utf-8")
    until = time.monotonic() + entry["meet"]["within"]
    while len(list(folder.iterdir())) < count and time.monotonic() < until:
        time.sleep(0.05)
    met = len(list(folder.iterdir())) >= count
time.sleep(entry.get("sleep", 0))
if entry.get("run"):
    subprocess.run(entry["run"], cwd=cwd, capture_output=True)
with open(os.environ["TRAIN_AGENTS_LOG"], "a", encoding="utf-8") as f:
    f.write(json.dumps({"agent": agent, "change": cwd.name, "start": start, "end": time.time(),
                        "prompt": argv[argv.index("-p") + 1], "markers": markers,
                        "met": met}) + "\\n")
if entry.get("exit"):
    print("the session failed", file=sys.stderr)
    sys.exit(entry["exit"])
reply = entry.get("reply")
if reply is None:
    if agent.startswith("reviewer-"):
        reply = "VERDICT: PASS\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
    elif agent == "arbiter":
        reply = "- DROPPED: nothing: nothing asked\\n"
    else:
        reply = "Done.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
print(json.dumps({"type": "system", "subtype": "init", "session_id": "s"}))
bash_calls(reply, 0)
print(json.dumps({"type": "assistant",
                  "message": {"role": "assistant", "content": [{"type": "text", "text": reply}]}}))
print(json.dumps({"type": "result", "is_error": False, "result": reply}))
"""


# How long a session given `meet` waits for the others, in seconds: a bound on a fault, never a
# pause, since sessions started together are all there at once; well short of a killed-loop
# test's `STARTED_WITHIN` (670 R14).
MEET_WITHIN = 30


def meet(folder: Path, count: int) -> dict:
    """A `fake_claude()` plan's `meet` entry: each session given it writes its own marker in
    `folder` as it starts, then waits until `count` markers are there, up to `MEET_WITHIN`, and
    logs whether they were (`met`)."""
    return {"dir": str(folder), "count": count, "within": MEET_WITHIN}


def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
    """A stand-in `claude` on PATH for the agents `train --run` starts. `plan` maps
    `<change>:<agent>` or `<agent>` (`reviewer-behaviour`, `arbiter`, `builder`) to what it
    does: `reply`, its text (a passing one by default); `write`, files to write in its worktree;
    `sleep`, seconds; `run`, a command (an argv) to run before it replies; `block`, a flag file:
    the first call writes it and `<flag>.started`, then waits for good, or the `block_call`th call
    (1-based, counting the agent's finished calls in that worktree) when set; `replies`, a reply
    for each finished call before it, the last for every later one; `once`, the entry used
    on the agent's first call in that worktree alone, every later call replying `then_reply` (a
    passing one when unset) and doing nothing else; `exit`, a code it exits with, once logged,
    replying nothing (596 R12); `meet`, a rendezvous `meet()` gives, met before any `sleep`.
    Returns a reader of the calls it finished, each with `agent`, `change`, `start`, `end`,
    `prompt`, `markers`, the loops' markers (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held,
    by name (228 R2), and `met`, whether its `meet` was met (`None` with none)."""
    bin_dir = tmp_path / "claude-bin"
    bin_dir.mkdir(exist_ok=True)
    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    (bin_dir / "claude").chmod(0o755)
    (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
    log = tmp_path / "agents.jsonl"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
    monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

    def calls() -> list[dict]:
        if not log.exists():
            return []
        return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

    return calls
