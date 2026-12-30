# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9d4d508f-bfbd-4a3d-83cd-97b01440755d
Task: build

### Call 1

Command:
    ls .sdlc/work/688-pr-landing-follow-ups/ && cat .sdlc/work/688-pr-landing-follow-ups/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    is the commit close pushed. `landing._pr_red_attempt()` writes a check's own link, else
    `<pr url>/checks` as now, and checks the address by the same rule before writing it, since a host's
    tracker may not. `docs/CONTRIBUTING.md`'s `proposal()` entry names the field as optional.

    **The tests.** In `tests/test_land_pr.py`: `unknown` joins the parametrized merge past a named
    check, from a merged pull request whose head isn't the commit close pushed; the red-check test
    asserts the whole line, for a check with its own link and for one without; a new test kills the
    train between `_pr_red()`'s two writes, and asserts that the next run records the FAIL, names the
    patch and pushes nothing. In `tests/test_archive.py`: `check_links` for a check run, a commit
    status, a passing check, and an address with a newline, another scheme or no value.

    **The docs.** The `pr_checks` section in `docs/REFERENCE.md` gains a short paragraph: the pull
    request's own workflow runs the gate, so pin each required check to the app that reports it in the
    ruleset, and list `.github/workflows/` under `[review] sensitive`. It says the plugin checks neither.

    Nits taken in: 2026-12-30-36, 2026-12-30-37, 2026-12-30-38.
    ?? .sdlc/work/
    4bb6f11d Close 714-pr-landings-run-the-suite-once
    3c758e44 This repo's pull-request landings run the suite once, in CI
    fdb960b3 Close 708-pr-landing-remote-check-is-the-gate

### Call 2

Command:
    grep -n -A12 -E '2026-12-30-(14|34|35|36|37|38)\b' .sdlc/work/inbox.md | head -150; ls .sdlc/work/688-pr-landing-follow-ups/runs
Exit: 0
Output:
    ugrep: warning: .sdlc/work/inbox.md: No such file or directory
    builder.sessions
    machine-use.jsonl
    session-start.jsonl

### Call 3

Command:
    grep -n -A3 -E '^\[register\]' -A3 .sdlc/config.toml; uv run --quiet --script scripts/sdlc.py entries 2026-12-30-14 2026-12-30-34 2026-12-30-35 2026-12-30-36 2026-12-30-37 2026-12-30-38 2>&1 | head -200
Exit: 0
Stages: 0 0
Output:
    ## [2026-12-30-37] [nit] the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[review] sensitive`, since the PR's own workflow runs the gate

    Raised by the security review of 708-pr-landing-remote-check-is-the-gate, round 1: docs/REFERENCE.md:576: the `pr_checks` section should tell a host to pin each required check's source in the ruleset and to list `.github/workflows/` as `[re

    Theme: docs
    Paths: docs/REFERENCE.md
    Cost: S
    Value: med
    Raised by: 708-pr-landing-remote-check-is-the-gate (contract)

    ## [2026-12-30-38] [nit] R8 says the FAIL attempt names each failing check's conclusion and link.

    Raised by the test review of 708-pr-landing-remote-check-is-the-gate, round 1: `.sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md`: R8 says the FAIL attempt names each failing check's conclusion and link. The builder wrote

    Theme: tests
    Paths: .sdlc/work/708-pr-landing-remote-check-is-the-gate/build/round-1.md
    Cost: S
    Value: med
    Raised by: 708-pr-landing-remote-check-is-the-gate (correctness)

### Call 4

Command:
    grep -n -E 'def (way_refusal|by_refusal|asking_refusal|_train_begin)|AGENT_SESSION_ENV' plugins/factory/scripts/*.py | head -50
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:8945:        why = f"tell is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:9154:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:9155:        return f"{what} is the person's write, never an agent's: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:9226:    (`AGENT_SESSION_ENV`), with no words, a name that is no id, a rank that is none (485 R3) or a
    plugins/factory/scripts/factory.py:9317:    (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
    plugins/factory/scripts/factory.py:9323:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:10363:    told[AGENT_SESSION_ENV] = "1"
    plugins/factory/scripts/factory.py:15649:    if os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:15651:            f"a spike is the person's, in a session of their own: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/factory.py:16029:    elif mode and os.environ.get(AGENT_SESSION_ENV):
    plugins/factory/scripts/factory.py:16030:        refusal = f"a spike is the person's, in a session of their own: {AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/landing.py:1145:def asking_refusal(root: Path) -> str | None:
    plugins/factory/scripts/landing.py:1149:    if os.environ.get(factory.AGENT_SESSION_ENV):
    plugins/factory/scripts/landing.py:1152:            f"session: {factory.AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/patch_round.py:397:    if os.environ.get(factory.AGENT_SESSION_ENV):
    plugins/factory/scripts/patch_round.py:398:        why = f"a patch round is the person's, never an agent's: {factory.AGENT_SESSION_ENV} is set"
    plugins/factory/scripts/train.py:849:def _train_begin(
    plugins/factory/scripts/train.py:980:def way_refusal(main: Path, idents: list[str], by: str) -> str | None:
    plugins/factory/scripts/train.py:990:    if os.environ.get(factory.AGENT_SESSION_ENV):
    plugins/factory/scripts/train.py:992:                f"{factory.AGENT_SESSION_ENV} is set")  # fmt: skip

### Call 5

Command:
    sed -n 840,1030p plugins/factory/scripts/train.py; sed -n 7425,7460p plugins/factory/scripts/factory.py; sed -n 1140,1160p plugins/factory/scripts/landing.py
Exit: 0
Output:
            return None, f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"
        return shown_path(root, where / LAND_SHOWN_TEXT), None


    def asking_refusal(root: Path) -> str | None:
        """Why `land-check --asking` may not record a question here (510 R7), or None: only a question
        a person is asked is recorded, so neither an agent's session nor autopilot, which asks no
        one, can make a line no person saw read as unchanged."""
        if os.environ.get(factory.AGENT_SESSION_ENV):
            return (
                "land-check --asking records the question a person is asked, never in an agent's "
                f"session: {factory.AGENT_SESSION_ENV} is set"
            )
        if factory.autopilot_running(root):
            return "land-check --asking records the question a person is asked: autopilot asks no one"
        return None


    def shown_path(root: Path, path: Path) -> str:
        """`path` as a preview names it (510 R6): from the main checkout when inside it, else whole."""

### Call 6

Command:
    echo "env=${SDLC_FACTORY_AGENT_SESSION:-unset} cpus=$SDLC_CPUS"; grep -rn 'AGENT_SESSION\|SDLC_FACTORY_AGENT_SESSION' tests/ | head -40; grep -rln -- '"--begin"' tests/ | head
Exit: 0
Stages: 0 0
Output:
    tests/test_patch_round.py:198:    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    tests/test_factory_spike.py:211:        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:226:        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:239:        assert factory.AGENT_SESSION_ENV in out["refusals"][0], out
    tests/test_supervisor.py:248:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:250:    assert env.get(factory.AGENT_SESSION_ENV) == "1"
    tests/test_supervisor.py:253:    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    tests/test_supervisor.py:411:            monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:481:        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:510:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:513:    assert code == 1 and factory.AGENT_SESSION_ENV in out["refusals"][0], out
    tests/test_supervisor.py:726:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_supervisor.py:728:    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    tests/test_factory_decisions.py:3162:        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_machine.py:2029:    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    tests/test_machine.py:2031:    marker = factory.AGENT_SESSION_ENV
    tests/test_train_lifecycle.py
    tests/test_land_pr.py
    tests/test_autopilot.py
    tests/fixtures/evidence-part-behaviour.evidence.md

### Call 7

Command:
    sed -n 355,380p tests/conftest.py; grep -n 'def factory_tell_env\|autouse' tests/conftest.py | head; sed -n 4915,4940p tests/test_train.py
Exit: 0
Output:
    @contextlib.contextmanager
    def _as_person():
        """The person's own commands, `patch` among them, refused inside an agent's session (456 R10):
        this suite may run in a builder's, so the marker is taken out for the block."""
        said = os.environ.pop(factory.AGENT_SESSION_ENV, None)
        try:
            yield
        finally:
            if said is not None:
                os.environ[factory.AGENT_SESSION_ENV] = said


    def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
        """The person's patch round on change `tree`, put back by a train, through `done`: `start`
        offers its kept landing line, `patch` opens it, the builder's edit writes `text` to `fixed`
        and its report, the patch gate passes, each reviewer passes when a review is due, and
        `patch-verdicts --record` ends it. The evidence
        judge, which reads a session's own stream, is stood in for."""

### Call 8

Command:
    grep -rn '_train_begin\|"--begin"\|train(.*begin\|begin=' tests/*.py | awk -F: '{print $1}' | sort | uniq -c
Exit: 0
Stages: 0 0 0 0
Output:
      23 tests/test_autopilot.py
       1 tests/test_land_direct_train.py
       4 tests/test_land_pr.py
      19 tests/test_land.py
       1 tests/test_modules.py
       5 tests/test_train_lifecycle.py
      16 tests/test_train.py
       1 tests/train_driver.py

### Call 9

Command:
    grep -n '_train_begin\|"--begin"\|begin=' tests/test_land.py tests/test_train.py tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land_direct_train.py tests/train_driver.py tests/test_modules.py | head -80
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py:1292:        begin=[trees[0].name],
    tests/test_train.py:1300:def test_train_begin_and_end_are_logged(tmp_path, capsys) -> None:
    tests/test_train.py:3860:        code, out = _run(capsys, factory.train.cmd_train, root, begin=["1"], by="auto")
    tests/test_train.py:4394:def test_train_begin_records_the_findings_its_yes_saw(tmp_path, capsys) -> None:
    tests/test_train.py:5000:    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by="person")
    tests/test_train.py:6997:def test_no_train_begins_in_pr_mode_with_a_prerequisite_unmet(tmp_path, capsys) -> None:
    tests/test_train.py:7006:    code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="auto")
    tests/test_train.py:9940:    return _run(capsys, factory.train.cmd_train, root, begin=[t.name for t in trees], by="person")
    tests/test_land_pr.py:203:    return _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    tests/test_land_pr.py:278:def test_a_base_only_behind_is_pulled_and_the_train_begins(tmp_path, fake, remote, capsys) -> None:
    tests/test_land_pr.py:325:    code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
    tests/test_land_pr.py:1068:        out = {"state": "begun"} if argv[:2] == ["train", "--begin"] else outs.get(argv[0], {})
    tests/test_train_lifecycle.py:54:    assert factory.train.cmd_train(begun, begin=["001", "002"], by="auto") == 0
    tests/test_train_lifecycle.py:154:        "--begin": {"begin": ["001", "002"], "by": "auto"}, "--eject": {"eject": "001"},
    tests/test_train_lifecycle.py:367:def test_a_train_begins_only_in_the_states_the_table_lets_it(
    tests/test_train_lifecycle.py:762:    "train._train_begin": (
    tests/test_train_lifecycle.py:763:        lambda root, run: _said(root, run, begin=["008"], by="person").split(" (")[0],
    tests/test_land_direct_train.py:319:    return lp._run(capsys, factory.train.cmd_train, root, begin=list(names), by=by, way=way)
    tests/train_driver.py:106:            capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
    tests/test_modules.py:243:    "_train_begin",

### Call 10

Command:
    grep -rln "train_driver\|'--begin'\|\"--begin\"" tests/*.py; grep -rn 'pytestmark' tests/test_land.py tests/test_train.py tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land_direct_train.py tests/test_autopilot.py
Exit: 0
Output:
    tests/factory_helpers.py
    tests/in_process.py
    tests/round_gate.py
    tests/test_autopilot.py
    tests/test_indicators.py
    tests/test_land_pr.py
    tests/test_land.py
    tests/test_round_gate.py
    tests/test_train_lifecycle.py
    tests/test_train.py
    tests/uv_run.py

### Call 11

Command:
    grep -n "train_driver\|--begin" tests/factory_helpers.py tests/in_process.py tests/round_gate.py tests/test_indicators.py tests/test_round_gate.py tests/uv_run.py tests/test_autopilot.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:35:from train_driver import fake_claude
    tests/test_autopilot.py:381:    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    tests/test_autopilot.py:407:    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    tests/test_autopilot.py:416:    yet) is held before any `train --begin`, its reason naming the signal, since only the
    tests/test_autopilot.py:441:    begun = next(c for c in calls if c[:2] == ["train", "--begin"])
    tests/test_autopilot.py:481:    """635 R1: no acceptance check runs before `train --begin`; after it, `accept` runs once for
    tests/test_autopilot.py:483:    and no `PASS` either: `--begin`'s list is the one rule, never `_accept_state()`."""
    tests/test_autopilot.py:491:        "train --begin": (0, {"state": "begun", "accept": [due]}),
    tests/test_autopilot.py:498:    assert accepts[0] > _at(calls, "train", "--begin")[0], "no check before the train begins"
    tests/test_autopilot.py:505:    """635 R2 (bug 2026-12-27-23): a far-behind change `--begin` brought up has its checks run
    tests/test_autopilot.py:511:        "train --begin": (0, {"state": "begun", "brought_up": {far: "moved"}, "accept": [far]}),
    tests/test_autopilot.py:524:    """635 R3, R4: after `--begin`, a change whose checks fail and one whose checks run out of
    tests/test_autopilot.py:534:        "train --begin": (0, {"state": "begun", "accept": names}),
    tests/test_autopilot.py:552:        ["land-check"], ["train", "--begin"], ["accept"], ["accept"], ["accept"],
    tests/test_autopilot.py:570:        "train --begin": (0, {"state": "begun", "accept": [broke, fine]}),
    tests/test_autopilot.py:586:    """308 R10, 635 R10: a change whose `PASS` stands on a tree `--begin` didn't move (its
    tests/test_autopilot.py:592:        "train --begin": (0, {"state": "begun", "accept": [plain]}),
    tests/test_autopilot.py:598:    assert _at(calls, "accept")[0] > _at(calls, "train", "--begin")[0], calls
    tests/test_autopilot.py:604:    ran out of time (`precheck`'s) is held before `land-check` and `--begin`, nothing run again;
    tests/test_autopilot.py:605:    after `--begin`, one whose own `accept` runs out of time is held saying so, one that failed in

### Call 12

Command:
    grep -n 'AGENT\|agent' tests/test_land_direct_train.py | head; sed -n 300,330p tests/test_land_direct_train.py
Exit: 0
Output:
    def _asked(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
        """`_host()`, its question asked as the land skill's Step 2 asks it: `land-check --asking`."""
        root = _host(tmp_path, config)
        _land_check(root, capsys, asking=True)
        return root


    def _begin(root, capsys, by: str = "person", way: str | None = "direct", names=("001", "002")):
        return lp._run(capsys, factory.train.cmd_train, root, begin=list(names), by=by, way=way)


    @pytest.mark.parametrize(
        "case", ["auto", "autopilot", "agent", "local", "unasked", "unoffered", "later"]
    )
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, in an agent's session (D6),
        whatever `LAND_SHOWN` says, a base landing here, and a question that didn't offer it for every
        change named, each before the base is pulled or the state written; and, after begin's pull,
        when pr-check no longer offers it."""
        config = lp.GITHUB + "[git]\n" + DIRECT_ROLE if case == "local" else lp.PR + DIRECT_ROLE

### Call 13

Command:
    sed -n 330,375p tests/test_land_direct_train.py; sed -n 180,210p tests/test_land_pr.py
Exit: 0
Output:
        sha = _git(clone, "rev-parse", "main")
        pr = next(p for p in fake()["prs"] if p["headRefName"] == branch and p["state"] == "OPEN")
        fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
        return sha


    def _first_parent(root: Path) -> list[str]:
        return _git(root, "log", "--first-parent", "--format=%s", "main").splitlines()


    def _begin(root: Path, capsys, by: str = "person", *idents: str) -> tuple[int, dict]:
        names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
        return _run(capsys, factory.train.cmd_train, root, begin=names, by=by)


    # ---------------------------------------------------------------- R1, R2: pr-check before anything


    def _rebase_off(root: Path, fake) -> None:
        fake.set(allows={"rebaseMergeAllowed": False})

### Call 14

Command:
    grep -n 'check_runs\|def proposal\|statusCheckRollup\|detailsUrl\|targetUrl' scripts/trackers/github.py
Exit: 0
Output:
    104:    "number,url,state,headRefOid,mergeCommit,latestReviews,statusCheckRollup,mergeable,"
    140:def check_runs(rollup: list[dict]) -> dict[str, str]:
    195:def proposal_of(pr: dict) -> dict:
    213:        "checks": checks_state(pr.get("statusCheckRollup") or []),
    214:        "check_runs": check_runs(pr.get("statusCheckRollup") or []),
    393:    def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
    395:        state, head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable,
    396:        behind, auto_merge, why}`, `check_runs` each check's word by its name (`check_runs()`).

### Call 15

Command:
    sed -n 95,235p scripts/trackers/github.py; sed -n 390,425p scripts/trackers/github.py
Exit: 0
Output:
            pr, why = self._read("pr", "view", str(ref), "--json", PR_FIELDS, timeout=timeout)
            state = str(pr.get("state") or "").lower() if isinstance(pr, dict) else ""
            if state not in ("open", "merged", "closed"):
                blank = dict.fromkeys(proposal_of({"number": None, "url": None, "state": None}))
                why = why or f"gh pr view gave no state for {ref}"
                return {**blank, "state": "unknown", "why": why}
            return proposal_of(pr)

        def open_proposals(self, base: str, limit: int, timeout: float) -> dict:
            """This repo's own open pull requests into `base`, a fork's left out, from one listing of
            the newest `limit` within `timeout` seconds: `{open, more, why}`, each of `open` in
            `proposal()`'s shape with its `branch` and `title`, `more` whether the limit cut the
            listing. One that can't be read is none, with `why`. Reads the network."""
            rows, why = self._read(
                "pr", "list", "--base", base, "--state", "open", "--limit", str(limit + 1),
                "--json", PR_LISTED, timeout=timeout,
            )  # fmt: skip
            if not isinstance(rows, list):
                return {"open": [], "more": False, "why": why or "gh pr list printed no list"}
            return {

### Call 16

Command:
    grep -n 'pr_checks\|check_runs\|pr_gate' scripts/closing.py scripts/sdlc.py scripts/run_records.py plugins/factory/scripts/landing.py | head -60
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:2002:    requests' named checks are the gate (`pr_gated()`, 708 R13), `{rest, checks}`, the gate's
    plugins/factory/scripts/landing.py:2076:    if pr_gate:
    plugins/factory/scripts/landing.py:2078:            rest=pr_gate["rest"], checks=", ".join(pr_gate["checks"]), base=base,
    plugins/factory/scripts/landing.py:2197:    pr_gate: dict | None = None,
    plugins/factory/scripts/landing.py:2209:    With `pr_gate`, `land_question()`'s, the gate is said as `PR_GATE_SHORT` (708 R13)."""
    plugins/factory/scripts/landing.py:2213:    if pr_gate:
    plugins/factory/scripts/landing.py:2214:        gate = PR_GATE_SHORT.format(rest=pr_gate["rest"])
    plugins/factory/scripts/landing.py:2381:    pr_gate = {"rest": rest or PR_REST_NONE, "checks": checks} if checks else None
    plugins/factory/scripts/landing.py:2382:    gated = gated or bool(pr_gate)
    plugins/factory/scripts/landing.py:2392:            batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer, pr_gate
    plugins/factory/scripts/landing.py:2394:        short = land_short(batch, base, gated, pr, joins, offer, pr_gate)
    plugins/factory/scripts/landing.py:4076:    requests' named checks are the gate (`pr_gated()`, 708), close's `pr_gate` decides: an open
    plugins/factory/scripts/landing.py:4101:    gate = shown.get("pr_gate") if pr_gated(root, state) else None
    plugins/factory/scripts/landing.py:4110:    if pr_gated(root, state) and gate != "passed":
    plugins/factory/scripts/landing.py:4129:    """Close's `pr_checks` as a stop names them, each with its state (708)."""
    plugins/factory/scripts/landing.py:4130:    checks = shown.get("pr_checks") or {}
    plugins/factory/scripts/landing.py:4146:    checks = shown.get("pr_checks") or {}
    plugins/factory/scripts/landing.py:4450:    checks are the gate (`pr_gated()`), `pr`, whatever covered it at the tip (708 R11)."""
    plugins/factory/scripts/landing.py:4452:    if pr_gated(root, named[0] if named else None):
    plugins/factory/scripts/landing.py:4606:        state, name, factory.train._train_took_part(root, state, name), pr_gated(root, state)

### Call 17

Command:
    sed -n 2420,2475p scripts/closing.py; sed -n 4065,4240p plugins/factory/scripts/landing.py
Exit: 0
Output:
        if shown.get("fold"):
            return stop(f"others pushed to {name}'s branch, which close asks to fold in")
        offer = shown.get("direct") or {}
        if shown.get("state") is None:
            if not (shown.get("asks") and offer.get("offered") and offer.get("approves")):
                why = offer.get("why") or "close --check doesn't offer it"
                return stop(f"a direct landing of {name} isn't offered now: {why}")
            _, why = _approved(state, name, shown)
            if why:
                return stop(why)
            flags = ["--way", "direct", "--approved", offer["approves"]]
        else:
            flags = []  # close's own record of a direct landing, which it finishes asking nothing
        mine["direct"] = {"commits": _own_commits(root, state["base"])}
        factory.train.write_train(main, state)
        code, closed, said = factory._sdlc(["close", num, *flags], main)
        return _direct_closed(root, main, folder, state, code, closed, said)


    def _direct_closed(

### Call 18

Command:
    grep -n 'check_runs' tests/*.py | head -30; grep -n 'def test.*pr_gate\|pr_gate(' tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py:3984:    """708 R6: `check_runs` keys a check run by its `name` and a commit status by its `context`,
    tests/test_archive.py:3994:    assert said["check_runs"] == {"check": "failing", "lint": "pending", "deploy": "passing"}
    tests/test_archive.py:3996:    assert github.proposal_of({**pr, "statusCheckRollup": []})["check_runs"] == {}
    tests/test_archive.py:4006:        ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "passing"}},
    tests/test_archive.py:4008:        ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "failing"}},
    tests/test_archive.py:4010:        ({"state": "open", "head": PUSHED, "check_runs": {"check": "passing", "lint": "pending"}},
    tests/test_archive.py:4012:        ({"state": "merged", "head": PUSHED, "check_runs": {"check": "passing"}},
    tests/test_archive.py:4014:        ({"state": "open", "head": "b" * 40, "check_runs": {"check": "passing", "lint": "passing"}},
    tests/test_archive.py:4017:        ({"state": "unknown", "head": None, "check_runs": None},
    tests/test_archive.py:4025:    tracker giving no `check_runs` never makes it."""
    tests/test_ci.py:236:            return {"total_count": len(self.checks), "check_runs": self.checks}
    tests/test_factory_gate.py:1951:def test_check_runs_the_base_branchs_command_and_exits_with_its_code(tmp_path, capfd) -> None:
    tests/test_factory_gate.py:2460:def test_a_check_runs_again_on_what_never_passed(tmp_path, capfd, since) -> None:
    tests/test_factory_gate.py:2584:def test_a_check_runs_round_remote_first_and_is_taken_as_a_round_gate(
    tests/test_factory_gate.py:3294:def test_check_runs_here_by_the_rule(tmp_path, capfd) -> None:
    tests/test_land.py:3183:def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    tests/test_land.py:3212:def test_precheck_runs_checks_in_the_prescribed_shapes(tmp_path, capsys) -> None:
    tests/test_round_gate.py:276:def test_check_runs_every_step_in_order(tmp_path: Path) -> None:
    tests/test_archive.py:4026:    assert sdlc.closing.pr_gate(["check", "lint"], answer, PUSHED) == (states, gate)
    tests/test_land_pr.py:1190:def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote) -> None:

### Call 19

Command:
    sed -n 3970,4030p tests/test_archive.py; grep -n 'Scope: pr\|failing, \|merged_past\|merged.*past\|_kill\|def test.*red' tests/test_land_pr.py | head -40
Exit: 0
Stages: 0 0
Output:
    908:def _kill_before_close_records(monkeypatch) -> None:
    921:def _kill_in_the_finish(monkeypatch) -> None:
    935:    "kill", [_kill_after_close, _kill_before_close_records, _kill_in_the_finish]
    937:def test_a_killed_train_proposes_once(tmp_path, fake, remote, capsys, monkeypatch, kill) -> None:
    943:    if kill is _kill_in_the_finish:
    977:    _kill_before_close_records(monkeypatch)
    1239:    `Scope: pr_rest`, never `check`, and the change lands `gate=pr`."""
    1247:    assert text.startswith("GATE: PASS\n") and "Scope: pr_rest\n" in text, text
    1263:    assert _ran(tmp_path) == [] and "Scope: pr_rest\n" in text and "GATE: PASS" in text, text
    1267:def test_a_leak_reddens_the_pull_request_gate(tmp_path, fake, remote, capsys) -> None:
    1282:def test_a_red_remainder_is_bisected_by_pr_rest(tmp_path, fake, remote, capsys) -> None:
    1335:    assert "Scope: pr_rest" in _gate_text(tree) and _gate_text(tree).count("## Attempt") >= 2
    1428:def test_a_red_check_puts_the_change_back_in_line(tmp_path, fake, remote, capsys) -> None:
    1430:    its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
    1445:    assert text.startswith("GATE: FAIL\n") and "Scope: pr\n" in text, text
    1446:    assert f"Build: {mine['stacked'][:16]}\n" in text and "lint: failing, " in text, text
    1455:def test_an_unvouched_pr_red_is_a_forged_record(tmp_path, fake, remote, capsys) -> None:
    1456:    """708 R8: a `Scope: pr` FAIL the script didn't write is never a verdict: the train stops on
    1476:def test_a_patched_red_is_proposed_again_by_close_itself(tmp_path, fake, remote, capsys) -> None:
    1506:def test_autopilot_s_train_stops_on_a_red_check_and_moves_no_branch(

### Call 20

Command:
    sed -n 1340,1560p tests/test_land_pr.py
Exit: 0
Output:
        code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
        assert code == 0 and [e["change"] for e in out["left_proposed"]] == [tree.name], out
        assert not out["put_back"] and _git(tree, "rev-parse", "HEAD") == head


    def test_a_halted_round_on_an_open_pull_request_stops(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """708 R10: a patch halt that would put the change back stops the train instead, its branch
        where it was."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(
            pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")]
        )
        assert _close(_to(root, capsys), capsys)[1]["state"] == "red"
        monkeypatch.setattr(factory.train, "_patch_halt", lambda *a: "a fourth round is due")
        head = _git(tree, "rev-parse", "HEAD")
        reading = _to(root, capsys, "eject", "stop", "patch")
        assert reading["next"] == "stop" and "a fourth round is due" in reading["reason"], reading
        assert "never put back" in reading["reason"] and _git(tree, "rev-parse", "HEAD") == head

### Call 21

Command:
    sed -n 880,1000p tests/test_land_pr.py; grep -n 'def _close\b\|def _to\b\|def _gate_text\|def _ran\|def _spy\|def _merge' -A12 tests/test_land_pr.py | head -90
Exit: 0
Stages: 0 0
Output:
    1171-    return (
    1172-        config + "[commands]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in commands.items())
    1173-    )
    1174-
    1175-
    1176-def _gated_repo(tmp_path: Path, fake, rest: str | None = "rest", config: str = GATED) -> Path:
    --
    1186:def _gate_text(tree: Path) -> str:
    1187-    return factory.land_gate_path(_folder(tree), 1).read_text(encoding="utf-8")
    1188-
    1189-
    1190-def test_pr_gated_is_read_from_the_base_branch_alone(tmp_path, fake, remote) -> None:
    1191-    """708 R2: the mode only where the base's committed config says `land = "pr"` and names
    1192-    `pr_checks`, the train not begun `--way direct`; never a change's own worktree's."""
    1193-    root = _gated_repo(tmp_path, fake)
    1194-    assert factory.landing.pr_gated(root) and factory.landing.pr_gated(root, {"base": "main"})
    1195-    assert not factory.landing.pr_gated(root, {"base": "main", "way": "direct"}), "direct"
    1196-    (tmp_path / "local").mkdir()
    1197-    local = _repo(tmp_path / "local", GITHUB + '[git]\npr_checks = ["check"]\n')
    1198-    assert not factory.landing.pr_gated(local), "a local base naming pr_checks"

### Call 22

Command:
    for f in test_land test_train test_land_pr test_train_lifecycle test_land_direct_train; do echo "== $f"; grep -n '^import\|^from\|^[A-Z_]* = ' tests/$f.py | head -30; done
Exit: 0
Output:
    545:PATCHED_ONLY = "land --patched is a train's step"
    577:MEMBER_READERS = {
    719:LOOP = f"landing loop not running: rerun /sdlc-factory:land {NAME.split('-')[0]}"
    720:RERUN = "the landing loop isn't running: /sdlc-factory:land 008 takes it from its last step"
    724:TRAIN_READERS = {
    808:PASSES_ON = {
    830:SCHEDULES = {
    869:ASKED = {
    == test_land_direct_train
    9:from __future__ import annotations
    11:import json
    12:from pathlib import Path
    14:import in_process
    15:import pytest
    16:import test_land_pr as lp
    17:import test_pull_request as pr
    21:DIRECT_ROLE = 'direct = "write"\n'
    23:AUTO_OFF = "[land]\nauto = false\n"
    98:PREVIEW = (
    105:TODAY = {

### Call 23

Command:
    sed -n 95,112p tests/train_driver.py; grep -ln 'begin=' tests/*.py
Exit: 0
Output:
        says comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
        `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
        failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
        every reading, an `eject`'s with what `--eject` printed as `did`."""
        if begin is not None and factory.read_train(root) is None:
            code, out = _run(
                capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
            )
            assert code == 0 and out["state"] == "begun", out
        readings: list[dict] = []
        for _ in range(limit):
            code, out = _run(capsys, factory.train.cmd_train, root)
            readings.append(out)
    tests/test_autopilot.py
    tests/test_land_direct_train.py
    tests/test_land_pr.py
    tests/test_land.py
    tests/test_train_lifecycle.py
    tests/test_train.py
    tests/train_driver.py

### Call 24

Command:
    grep -ln 'drive_train' tests/test_*.py
Exit: 0
Output:
    tests/test_indicators.py
    tests/test_land_direct_train.py
    tests/test_land_pr.py
    tests/test_land.py
    tests/test_train_lifecycle.py
    tests/test_train.py

### Call 25

Command:
    grep -n 'begin=' tests/test_autopilot.py | head
Exit: 0
Stages: 0 0
Output:
    96:        ("train", lambda: factory.train.cmd_train(root, begin=["008"], by="autopilot")),
    4610:            code, out = lp._run(capsys, fac.train.cmd_train, cwd, begin=ids, by="autopilot")

### Call 26

Command:
    sed -n 26,46p tests/test_land.py; sed -n 34,52p tests/test_train.py; sed -n 22,40p tests/test_land_pr.py; sed -n 34,40p tests/test_train_lifecycle.py; sed -n 14,24p tests/test_land_direct_train.py
Exit: 0
Output:
    GITHUB = '[archive]\ntarget = "github"\n'
    # Landing through pull requests, its register on GitHub's issues as pr-check asks (595).
    PR = GITHUB + '[register]\nbackend = "issues"\n[git]\nland = "pr"\n'
    from train_driver import _run, drive_train, file_ruling

    records = factory.run_records
    TRAIN, MEMBER = records.TRAIN_LIFECYCLE, records.MEMBER_LIFECYCLE
    MINE, NEXT = "001-aa", "002-bb"
    board = sdlc._load_board()

    import in_process
    import pytest
    import test_land_pr as lp
    import test_pull_request as pr

    fake, remote = pr.fake, pr.remote  # the fake `gh`, and the bare remote
    sdlc, closing = pr.sdlc, pr.sdlc.closing
    DIRECT_ROLE = 'direct = "write"\n'
    factory, landing = lp.factory, lp.factory.landing
    AUTO_OFF = "[land]\nauto = false\n"

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    MARK = ("# A train begun by the person or a batch is refused in an agent's session (688), and a builder\n"
            "# may run this suite in one: each test here runs as the person unless it sets the marker.\n"
            'pytestmark = pytest.mark.usefixtures("as_the_person")\n')
    edits = {
     "tests/test_land.py": "from train_driver import drive_train\n\nROOT = ",
     "tests/test_train.py": "from uv_run import uv_script\n\nROOT = ",
     "tests/test_land_pr.py": "from train_driver import _run, drive_train, verdict\n\nROOT = ",
     "tests/test_land_direct_train.py": "import test_pull_request as pr\n\n",
    }
    for f, anchor in edits.items():
        p = Path(f); t = p.read_text()
        assert t.count(anchor) == 1, f
        head, rest = anchor.split("\n\n", 1)
        t = t.replace(anchor, head + "\n\n" + MARK + "\n" + rest, 1)
        p.write_text(t)
    EOF
    grep -n 'MINE, NEXT' tests/test_train_lifecycle.py
Exit: 0
Output:
    38:MINE, NEXT = "001-aa", "002-bb"

### Call 28

Command:
    git diff --stat && sed -n 18,30p tests/test_land_direct_train.py
Exit: 0
Output:
     tests/test_land.py              | 4 ++++
     tests/test_land_direct_train.py | 4 ++++
     tests/test_land_pr.py           | 4 ++++
     tests/test_train.py             | 4 ++++
     tests/test_train_lifecycle.py   | 3 +++
     5 files changed, 19 insertions(+)

    # A train begun by the person or a batch is refused in an agent's session (688), and a builder
    # may run this suite in one: each test here runs as the person unless it sets the marker.
    pytestmark = pytest.mark.usefixtures("as_the_person")

    fake, remote = pr.fake, pr.remote  # the fake `gh`, and the bare remote
    sdlc, closing = pr.sdlc, pr.sdlc.closing
    DIRECT_ROLE = 'direct = "write"\n'
    factory, landing = lp.factory, lp.factory.landing
    AUTO_OFF = "[land]\nauto = false\n"


    @pytest.fixture(autouse=True)

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_direct_train.py"); t = p.read_text()
    old1 = '''    "case", ["auto", "autopilot", "agent", "local", "unasked", "unoffered", "later"]
    )
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, in an agent's session (D6),
        whatever `LAND_SHOWN` says, a base landing here, and a question that didn't offer it for every
        change named, each before the base is pulled or the state written; and, after begin's pull,
        when pr-check no longer offers it."""'''
    new1 = '''    "case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"]
    )
    def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """R6: `--way direct` is refused for `--by auto` or `autopilot`, a base landing here, and a
        question that didn't offer it for every change named, each before the base is pulled or the
        state written; and, after begin's pull, when pr-check no longer offers it. In an agent's
        session it is refused with every other way (688,
        `test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session`)."""'''
    old2 = '''    if case == "agent":
            monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    '''
    assert t.count(old1) == 1 and t.count(old2) == 1
    t = t.replace(old1, new1).replace(old2, "")
    anchor = '''def test_only_a_direct_train_records_its_way('''
    new_test = '''@pytest.mark.parametrize("way", [None, "direct"])
    @pytest.mark.parametrize("by", ["person", "auto"])
    def test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session(
        tmp_path, fake, remote, capsys, monkeypatch, by, way
    ) -> None:
        """688: `train --begin --by person` or `--by auto`, with or without `--way`, is refused in an
        agent's session, naming `AGENT_SESSION_ENV`, before the base is pulled or any state written;
        out of one, the same command begins."""
        root = _asked(tmp_path, capsys)
        monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        calls = lp._spy(monkeypatch)
        code, out = _begin(root, capsys, by, way=way)
        assert code == 1 and factory.AGENT_SESSION_ENV in " ".join(out["refusals"]), out
        assert "pull-base" not in [c[0] for c in calls], calls
        assert factory.read_train(root) is None and not factory.train.train_path(root).exists()
        monkeypatch.delenv(factory.AGENT_SESSION_ENV)
        if by == "auto" and way:
            return  # refused on its own rule (R6), outside an agent's session too
        code, out = _begin(root, capsys, by, way=way)
        assert code == 0 and out["state"] == "begun", out


    '''
    assert t.count(anchor) == 1
    t = t.replace(anchor, new_test + anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "agent_s_session" -p no:randomly 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            calls = lp._spy(monkeypatch)
            code, out = _begin(root, capsys, by, way=way)
    >       assert code == 1 and factory.AGENT_SESSION_ENV in " ".join(out["refusals"]), out
    E       AssertionError: {'refusals': ["--way direct lands on a person's `yes, land directly`: a batch begun --by auto is proposed"]}
    E       assert (1 == 1 and 'SDLC_FACTORY_AGENT_SESSION' in "--way direct lands on a person's `yes, land directly`: a batch begun --by auto is proposed")
    E        +  where 'SDLC_FACTORY_AGENT_SESSION' = factory.AGENT_SESSION_ENV
    E        +  and   "--way direct lands on a person's `yes, land directly`: a batch begun --by auto is proposed" = <built-in method join of str object at 0x107336c88>(["--way direct lands on a person's `yes, land directly`: a batch begun --by
    E        +    where <built-in method join of str object at 0x107336c88> = ' '.join

    tests/test_land_direct_train.py:369: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land_direct_train.py::test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session[person-None]
    FAILED tests/test_land_direct_train.py::test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session[auto-None]
    FAILED tests/test_land_direct_train.py::test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session[auto-direct]
    3 failed, 1 passed, 32 deselected in 14.18s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "agent_s_session or way_direct_refuses" -p no:randomly 2>&1 | tail -3; uv run --group dev ruff check plugins/factory/scripts/train.py; uv run --group dev ruff format --check plugins/factory/scripts/train.py tests/
Exit: 1
Output:
    986 |     if by in ("person", "auto") and os.environ.get(factory.AGENT_SESSION_ENV):
    987 |         return (f"train --begin --by {by} lands on the person's answer or a batch's own "
    988 |                 f"approval, never in an agent's session: {factory.AGENT_SESSION_ENV} is set")  # fmt: skip
        |                                                                                                     ^^^^^^
    989 |     return None
        |

    Found 1 error.
    unformatted: File would be reformatted
       --> tests/test_land_direct_train.py:326:26
        |
    325 |
        - @pytest.mark.parametrize(
        -     "case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"]
        - )
    326 + @pytest.mark.parametrize("case", ["auto", "autopilot", "local", "unasked", "unoffered", "later"])
    327 | def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        |

    1 file would be reformatted, 226 files already formatted

### Call 31

Command:
    uv run --group dev ruff format tests/test_land_direct_train.py && uv run --group dev ruff check plugins/factory/scripts/train.py tests/
Exit: 0
Output:
    1 file reformatted
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_land_direct_train.py. Call Read before editing.]

### Call 32

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "agent_s_session" -p no:randomly 2>&1 | grep -E 'Error|passed|failed' | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'auto', 'base': 'main', ...}
    tests/test_land_direct_train.py:367: AssertionError
    E       AssertionError: {'refusals': ["--way direct lands on a person's `yes, land directly`: a batch begun --by auto is proposed"]}
    tests/test_land_direct_train.py:367: AssertionError
    2 failed, 2 passed, 32 deselected in 4.61s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "agent_s_session" -p no:randomly 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    4 passed, 32 deselected in 4.27s

### Call 34

Command:
    uv run --group dev ruff format tests/test_archive.py >/dev/null; uv run --group dev pytest -q tests/test_archive.py -k "links_each_failing" 2>&1 | grep -E '^E|passed|failed' | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'check_links'
    1 failed, 237 deselected in 0.33s
    [This command modified 1 file you've previously read: tests/test_archive.py. Call Read before editing.]

### Call 35

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "links_each_failing or check_by_its_name or named_check" 2>&1 | grep -E '^E|passed|failed' | head -5; uv run --group dev ruff check scripts/trackers/github.py tests/test_archive.py
Exit: 0
Output:
    10 passed, 228 deselected in 0.10s
    All checks passed!

### Call 36

Command:
    grep -rn 'check_runs' scripts/ plugins/ docs/ README.md --include=* | grep -v 'trackers/github.py' | head
Exit: 0
Output:
    scripts/closing.py:2445:    `check_runs`; else its word there, or `missing`. The gate is `passed` only when every one is
    scripts/closing.py:2447:    runs = (answer or {}).get("check_runs")
    docs/CONTRIBUTING.md:656:  head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable, behind,
    docs/CONTRIBUTING.md:659:  `check_runs`, optional, is each check on its head by name, one word each (`passing`, `failing`,

### Call 37

Command:
    sed -n 650,672p docs/CONTRIBUTING.md
Exit: 0
Output:
      request. A None `title` leaves an open one's text alone. With `withdraw`, a reason, it closes the
      open one with that comment, `number` None when none was open. It never merges, approves or reviews, and never opens a second;
    - `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,
      head, sha, approvals, approved, changes_requested, checks, check_runs, mergeable, behind,
      auto_merge, why}`, `state` being `open`, `merged`, `closed` or `unknown`, which is what an
      unreadable one is, or one that took more than `timeout` seconds, always with a `why`.
      `check_runs`, optional, is each check on its head by name, one word each (`passing`, `failing`,
      `pending`), which close reduces to the base's `[git] pr_checks` (708); without it every named
      check is `unknown`, never passing. `approved` and `changes_requested` are
      the host's verdict on the reviews (with none required, the reviews'), and `behind` whether the
      branch must be updated before it can merge. Close calls it with no `timeout`; `pr_reading.py`, for
      `status` and the board, with one, and caches the reading in `sdlc-pull-requests.json` in the git
      common dir (`PR_CACHE`). With `ref` None, what the repo allows: `{rebase, squash, merge,
      auto_merge, delete_branch, signed_in, why}`, each None when it couldn't be read. `delete_branch`
      is whether the host deletes a merged branch itself;
    - `open_proposals(base, limit, timeout)`: the repo's own open pull requests into `base`, a fork's
      left out, from one listing of the newest `limit`: `{open, more, why}`, each of `open` in
      `proposal()`'s shape with its `branch` and `title`, `more` whether the limit cut it, and `why` when
      it couldn't be read. `pr_reading.py` alone calls it, within `timeout` seconds and cached beside the
      others, for the teammates' changes `status` and the board show; a tracker without it shows none;

### Call 38

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "links_each_failing" 2>&1 | grep -E '^E|passed|failed' | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'check': 'https://github.com/o/r/actions/runs/1/job/2', 'ci': 'https://ci.example.com/build/9', 'newline': 'https://github.com/o/r/actions/runs/1/job/2
    E         GATE: PASS'}
    E       assert {'check': 'ht...\nGATE: PASS'} == {'check': 'ht....com/build/9'}

### Call 39

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "links_each_failing" 2>&1 | grep -E '^E|passed|failed' | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'check': 'https://github.com/o/r/actions/runs/1/job/3', 'ci': 'https://ci.example.com/build/9'}
    E       assert {'check': 'ht....com/build/9'} == {'check': 'ht....com/build/9'}
    E

### Call 40

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "links_each_failing" 2>&1 | tail -1; grep -n 'c.answer\b\|c.answer =' scripts/closing.py | head
Exit: 0
Stages: 0 0
Output:
    1 passed, 237 deselected in 0.06s
    2020:        sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.verified)
    2379:    said = (c.answer or {}).get("state")
    2390:    if c.answer:
    2391:        c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
    2438:        c.report["pr_checks"], c.report["pr_gate"] = pr_gate(named, c.answer, c.entry.get("pushed"))
    2529:    """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
    2538:        c.answer = dict(entry.get("seen") or {})
    2557:    c.answer = answer
    2747:    sha = (c.answer or {}).get("sha")
    2759:    merged = (c.answer or {}).get("state") == "merged"

### Call 41

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "link_is_reported" 2>&1 | grep -E '^E|passed|failed' | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: module 'sdlc_closing' has no attribute 'pr_check_links'
    E       AttributeError: module 'sdlc_closing' has no attribute 'pr_check_links'
    E       AttributeError: module 'sdlc_closing' has no attribute 'pr_check_links'

### Call 42

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "link_is_reported" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    7 passed, 238 deselected in 0.09s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "link_is_reported" 2>&1 | grep -E '^E  |passed|failed' | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'lint': 'htt...runs/1/job/2'} == {}
    E
    E         Left contains 1 more item:

### Call 44

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "link_is_reported" 2>&1 | tail -1; grep -rn 'pr_checks' docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    7 passed, 238 deselected in 0.09s
    docs/REFERENCE.md:37:pr_rest = "make rest-pr"                    # with git.pr_checks: what your CI leaves out, run once at a factory landing's tip
    docs/REFERENCE.md:110:pr_checks = ["check"]                       # optional, with land = "pr": the CI checks that gate a factory landing's pull requests in place of a local check
    docs/REFERENCE.md:576:**The pull request's checks as the gate: `[git] pr_checks`** (708). Where your CI runs your suite
    docs/REFERENCE.md:578:by the name GitHub shows (a job's name, or a status's context), in `[git] pr_checks`, and a factory
    docs/REFERENCE.md:593:- **While a change waits,** close's `--check` reports `pr_checks`, each named check `passing`,
    docs/REFERENCE.md:700:- with `[git] pr_checks` named, `required checks`: GitHub requiring each of them on the base
    docs/REFERENCE.md:3580:(it landed through a pull request whose checks the base names in `git.pr_checks` were its gate)

### Call 45

Command:
    sed -n 570,620p docs/REFERENCE.md; grep -n 'way direct\|--way' docs/REFERENCE.md plugins/factory/README.md | head -20
Exit: 0
Stages: 0 0
Output:
      by the train: it stops for `/sdlc:close NNN`.
    - **It lands `gate=pr`** on `Sdlc-Landed:` (*Metrics*). The landing question says the remainder
      runs once at the tip and each change is gated by its pull request's named checks.

    A direct landing, a direct train and `land = "local"` run the local gate in full, as before.

    **Skipping CI's run after the merge.** GitHub's rebase merge makes new commits, so your CI runs the
    suite again on the base branch. A host that wants to skip that run can, in its own workflow: on a
    push to the base branch, look up the merged pull request for the pushed commit and skip when its
    required checks passed on a head whose tree matches the pushed commit's tree (match by tree, since
    a rebase merge rewrites the commits). Keep the run for every other push: a direct landing, a
    release and a publish. The plugin writes neither the ruleset nor the workflow.

    **A direct train** (686). Where `[git] direct` names a role your account holds, the landing's
    question also offers `yes, land directly`, never on a clear batch, nor to autopilot. On it the train
    records `way: direct` and closes each change, but one the marshal adds, through `sdlc.py close NNN
    --way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
    docs/REFERENCE.md:620:--way direct` with the key close's `--check` printed: each `Close` pushed to the remote's base
    docs/REFERENCE.md:622:way=direct` on each. `train --begin --way direct` refuses `--by auto` or `autopilot`, an agent's
    plugins/factory/README.md:293:  through `sdlc.py close --way direct`, which pushes its `Close` to the remote's base itself, with no

### Call 46

Command:
    sed -n 618,628p docs/REFERENCE.md; sed -n 285,300p plugins/factory/README.md; grep -rn "agent's session" plugins/factory/README.md docs/REFERENCE.md | grep -i 'train\|begin\|land' | head
Exit: 0
Stages: 0 0 0
Output:
    landed and `git pull --ff-only` as the way on; the next run counts the move and gates again. A
    close stopped past its push is finished by the next run, and `train --stop` and `--eject` leave it
    for `/sdlc:close NNN`.
      (`reproposes`) and a vouched `Scope: pr` FAIL in its gate record, which a person's or a
      self-approving batch's train patches in place and close itself proposes again to the same pull
      request, while autopilot's, or a halted round, stops, never putting back a change whose pull
      request is open; and it lands `gate=pr`. The holds a change releases are reported once it is
      finished, never once it is proposed. The plugin
      never merges, approves or reviews a pull request, and on the plain `yes` the base branch is never
      pushed. Where the base branch's `[git] direct` names a role your account holds, the question also
      offers `yes, land directly` (686): the train then closes each change, but one the marshal adds,
      through `sdlc.py close --way direct`, which pushes its `Close` to the remote's base itself, with no
      pull request and no `wait`; a push refused or a race lost stops it with nothing landed, and the
      factory still pushes nothing of its own. When the
      base branch moves under the
      train, every change not landed re-stacks onto it and the tip is gated again, up to `[land] moves`
      times, but past a move that touches only the register it rebases each change as it closes, with
      no new gate or review and nothing counted against `[land] moves`. A rerun resumes a train under
      way, and the board shows each change's place in it. After
    plugins/factory/README.md:46:cut. A plain `land-check` writes neither; `--asking` is refused in an agent's session and under

### Call 47

Command:
    sed -n 38,50p plugins/factory/README.md; grep -n "never an agent's\|AGENT_SESSION\|agent's session" plugins/factory/README.md docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
    autopilot, which asks no one. The difference is only a way to read the terms: the yes approves
    them whole.

    Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    plugins/factory/README.md:46:cut. A plain `land-check` writes neither; `--asking` is refused in an agent's session and under
    plugins/factory/README.md:205:  `seed` has a folder for, the register on GitHub issues, an agent's session and autopilot; and
    plugins/factory/README.md:662:  for them, nor does a check inside an agent's session (its session, or per command the command that runs
    plugins/factory/README.md:667:  takes the slots past the turns first, as an accept does, and a check inside an agent's session
    plugins/factory/README.md:670:  agent's session is the exception: no step ahead that waits for cores holds anything back from it,
    plugins/factory/README.md:1212:agent's own session (`SDLC_FACTORY_AGENT_SESSION`, which every session `agent` starts is given),
    plugins/factory/README.md:1434:agent's session and under autopilot) records it, and only that run's new builder sessions start on
    plugins/factory/README.md:2192:supervisor ledger (`cmd_instruct()`), stay in `factory.py`, each refused in an agent's session.
    docs/REFERENCE.md:3605:  refuses inside an agent's session (`SDLC_FACTORY_AGENT_SESSION`, given to every session the
    docs/REFERENCE.md:3640:  acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
    docs/REFERENCE.md:3643:  session's context, writes nothing, and prints nothing inside an agent's session.
    docs/REFERENCE.md:3678:  the person's answer, never an agent's or autopilot's.
    docs/REFERENCE.md:3720:transcripts: `model=`, the model `runs/costs.jsonl` records for a factory agent's sessions (several
    docs/REFERENCE.md:3872:its caller already held (`nested`, a check inside an agent's session), the pool, and how it was
    docs/REFERENCE.md:3889:one another: a check inside an agent's session is in both. When building them fails, they are
    docs/REFERENCE.md:3899:version the change's transcript entries carry (the main session's, each factory agent's session's

### Call 48

Command:
    sed -n 1205,1218p plugins/factory/README.md
Exit: 0
Output:
    words to `runs/tell-from.md`, and `tell <NNN> --to direction --clarified` appends the approved
    text as the direction, with `  - CLARIFIED FROM: <your words>` on the line under it, in one
    person's write. No reader of the ledger's lines matches that indented line, so the builder builds
    to the approved text and can read what you said; and since only `tell`, refused in every agent's
    session, writes it (or the supervisor's `Edit` of a decision you answered, the same way), a
    `CLARIFIED FROM:` line always means the supervisor's wording, approved by you. A finding's answer
    can be clarified the same way, `tell <NNN> --to D<n> --clarified`. `tell` refuses inside an
    agent's own session (`SDLC_FACTORY_AGENT_SESSION`, which every session `agent` starts is given),
    at any stage but `build`, with an empty words file or one over a line, and with a `tell-from.md`
    that doesn't match `--clarified`: missing, empty, over a line or the same as the clarified text
    with it, or still holding words without it. The builder's next step carries every direction its
    session hasn't been
    sent (a rework, a fix, an answer, a mend), and when no builder step is ahead (a build waiting
    for its gate, or one ready for the approver) `verdicts` names `direct`, which resumes it with

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py"); t = p.read_text()
    old = '''def test_a_red_check_puts_the_change_back_in_line(tmp_path, fake, remote, capsys) -> None:
        """708 R8: a named check failing on the open pull request moves the change back to `live`,
        its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
        its stacked commit, which the train's next reading reads as its red and patches; nothing is
        pushed and nothing on GitHub changes."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        fake.pr(
            pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "FAILURE")]
        )
    '''
    new = '''JOB_LINK = "https://github.com/o/r/actions/runs/5/job/6"


    @pytest.mark.parametrize("link", [JOB_LINK, None, JOB_LINK + "\\nGATE: PASS"])
    def test_a_red_check_puts_the_change_back_in_line(tmp_path, fake, remote, capsys, link) -> None:
        """708 R8: a named check failing on the open pull request moves the change back to `live`,
        its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
        its stacked commit, which the train's next reading reads as its red and patches; nothing is
        pushed and nothing on GitHub changes. 688: the check's line names its own link where GitHub
        gives a plain one, else the pull request's checks page."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        lint = _run_of("lint", "FAILURE") | ({"detailsUrl": link} if link else {})
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), lint])
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    old2 = '''    assert f"Build: {mine['stacked'][:16]}\\n" in text and "lint: failing, " in text, text
        assert factory.vouched(tree, _folder(tree), factory.land_gate_path(_folder(tree), 1))
        assert (_git(remote, "for-each-ref"), json.dumps(fake()["prs"])) == before'''
    new2 = '''    assert f"Build: {mine['stacked'][:16]}\\n" in text, text
        shown = link if link == JOB_LINK else f"{pr['url']}/checks"
        assert f"\\n    lint: failing, {shown}\\n" in text and "GATE: PASS" not in text, text
        assert factory.vouched(tree, _folder(tree), factory.land_gate_path(_folder(tree), 1))
        assert (_git(remote, "for-each-ref"), json.dumps(fake()["prs"])) == before'''
    assert t.count(old2) == 1, t.count(old2)
    t = t.replace(old2, new2)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts" -p no:randomly 2>&1 | grep -E '^E  |passed|failed' | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: GATE: FAIL
    E
    E         ## Attempt 1
    E
    E         Verdict: PASS
    E         Command: echo rest >> "<tmp>/pytest-of-<user>/pytest-5470/test_a_red_check_puts_the_chan0/ran.log"
    E         Scope: pr_rest
    E         Build: 870ea547c8bcb066

### Call 50

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts" -p no:randomly 2>&1 | grep -E 'lint: failing|passed|failed|^FAILED' | head -8
Exit: 0
Stages: 1 0 0
Output:
    >       assert f"\n    lint: failing, {shown}\n" in text and "GATE: PASS" not in text, text
    E             lint: failing, https://github.com/o/r/pull/1001/checks
    E       assert ('\n    lint: failing, https://github.com/o/r/actions/runs/5/job/6\n' in 'GATE: FAIL\n\n## Attempt 1\n\nVerdict: PASS\nCommand: echo rest >> "/private/var/folders/77/7hp7dyv131s3j_278136t8cr0...#1001\'s named checks are red o
    FAILED tests/test_land_pr.py::test_a_red_check_puts_the_change_back_in_line[https://github.com/o/r/actions/runs/5/job/6]
    1 failed, 2 passed, 55 deselected in 5.95s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = '''    out = {"change": name, "state": "red", "pr": pr, "checks": checks}
        if why := _pr_red_attempt(root, folder, mine.get("stacked"), pr, checks):'''
    new = '''    out = {"change": name, "state": "red", "pr": pr, "checks": checks}
        links = shown.get("pr_check_links")
        links = links if isinstance(links, dict) else {}
        if why := _pr_red_attempt(root, folder, mine.get("stacked"), pr, checks, links):'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''def _pr_red_attempt(
        tree: Path, folder: Path, stacked: str | None, pr: dict, checks: dict
    ) -> str | None:
        """Append the red a pull request's named checks gave as a FAIL attempt, `Scope: pr`, to change
        `folder`'s landing gate record on its `stacked` commit (708 R8), vouched before it is written;
        `Exit: red`, nothing run here. Each failing check by its name, its state and where GitHub shows
        it, the pull request's checks. Why it couldn't, or None."""
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        built = stacked or factory._git(tree, "rev-parse", "HEAD") or ""
        attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        link = f"{pr['url']}/checks" if pr.get("url") else f"#{pr.get('number')}"
        red = [f"    {n}: {s}, {link}\\n" for n, s in checks.items() if s == "failing"]'''
    new = '''def _pr_red_attempt(
        tree: Path, folder: Path, stacked: str | None, pr: dict, checks: dict, links: dict | None = None
    ) -> str | None:
        """Append the red a pull request's named checks gave as a FAIL attempt, `Scope: pr`, to change
        `folder`'s landing gate record on its `stacked` commit (708 R8), vouched before it is written;
        `Exit: red`, nothing run here. Each failing check by its name, its state and where GitHub shows
        it: its own link in `links` (close's `pr_check_links`, 688) where `_safe_link()` keeps it, else
        the pull request's checks. Why it couldn't, or None."""
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        built = stacked or factory._git(tree, "rev-parse", "HEAD") or ""
        attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        page = f"{pr['url']}/checks" if pr.get("url") else f"#{pr.get('number')}"
        red = [f"    {n}: {s}, {_safe_link((links or {}).get(n)) or page}\\n"
               for n, s in checks.items() if s == "failing"]  # fmt: skip'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''# ---------------------------------------------------------------- landing directly (686)'''
    new = '''# The longest link a red attempt names (688), as the GitHub tracker's `LINK_MAX`.
    LINK_MAX = 500


    def _safe_link(value: object) -> str | None:
        """`value` when it is a plain `https://` address of at most `LINK_MAX` characters, with no
        whitespace or control character, else None (688): a host's own tracker may give any text, and
        a red attempt is a vouched record an agent reads, where a link must never add a line. A copy
        of the GitHub tracker's `safe_link()`, pinned to it by `tests/test_land_pr.py`. Pure."""
        if not isinstance(value, str) or not value.startswith("https://") or len(value) > LINK_MAX:
            return None
        if any(c.isspace() or not c.isprintable() for c in value):
            return None
        return value


    # ---------------------------------------------------------------- landing directly (686)'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts" -p no:randomly 2>&1 | tail -1; uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land_pr.py; uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/
Exit: 0
Output:
    3 passed, 55 deselected in 6.08s
    All checks passed!
    227 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 52

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py"); t = p.read_text()
    old = '''@pytest.mark.parametrize("link", [JOB_LINK, None, JOB_LINK + "\\nGATE: PASS"])
    def test_a_red_check_puts_the_change_back_in_line(tmp_path, fake, remote, capsys, link) -> None:
        """708 R8: a named check failing on the open pull request moves the change back to `live`,
        its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
        its stacked commit, which the train's next reading reads as its red and patches; nothing is
        pushed and nothing on GitHub changes. 688: the check's line names its own link where GitHub
        gives a plain one, else the pull request's checks page."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        lint = _run_of("lint", "FAILURE") | ({"detailsUrl": link} if link else {})
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), lint])
    '''
    new = '''FORGED = JOB_LINK + "\\nGATE: PASS"


    @pytest.mark.parametrize("link", [JOB_LINK, None, FORGED, "host"])
    def test_a_red_check_puts_the_change_back_in_line(
        tmp_path, fake, remote, capsys, monkeypatch, link
    ) -> None:
        """708 R8: a named check failing on the open pull request moves the change back to `live`,
        its pull request under `reproposes`, a vouched FAIL attempt `Scope: pr` naming the check on
        its stacked commit, which the train's next reading reads as its red and patches; nothing is
        pushed and nothing on GitHub changes. 688: the check's line names its own link where GitHub
        gives a plain one, else the pull request's checks page, also when a host's tracker hands
        close a link that would add a line (`host`)."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        lint = _run_of("lint", "FAILURE") | ({"detailsUrl": link} if link else {})
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), lint])
        if link == "host":
            real = factory.landing._close_check

            def forged(main, num):
                code, shown, said = real(main, num)
                return code, {**shown, "pr_check_links": {"lint": FORGED}}, said

            monkeypatch.setattr(factory.landing, "_close_check", forged)
    '''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''def test_an_unvouched_pr_red_is_a_forged_record('''
    new = '''@pytest.mark.parametrize(
        "value",
        [JOB_LINK, FORGED, "http://ci.example.com/1", "javascript:alert(1)", "", None, 7,
         "https://ci.example.com/a\\tb", "https://ci.example.com/a\\x1bb", "https://x/" + "a" * 490,
         "https://x/" + "a" * 491],
    )  # fmt: skip
    def test_the_landing_keeps_a_link_by_the_github_tracker_s_rule(value) -> None:
        """688: `landing._safe_link()` is a copy of the GitHub tracker's `safe_link()`, since the
        factory never loads the core's modules: the two keep and refuse the same addresses."""
        github = sdlc._tracker_module("github")
        assert factory.landing.LINK_MAX == github.LINK_MAX
        assert factory.landing._safe_link(value) == github.safe_link(value)


    def test_an_unvouched_pr_red_is_a_forged_record('''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_land_pr.py >/dev/null; uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts or github_tracker_s_rule" -p no:randomly 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    15 passed, 55 deselected in 8.34s
    [This command modified 1 file you've previously read: tests/test_land_pr.py. Call Read before editing.]

### Call 53

Command:
    grep -n '_safe_link((links' plugins/factory/scripts/landing.py
Exit: 0
Output:
    4170:    red = [f"    {n}: {s}, {_safe_link((links or {}).get(n)) or page}\n"

### Call 54

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts" -p no:randomly 2>&1 | grep -E '^FAILED|passed|failed' | head -5
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_land_pr.py::test_a_red_check_puts_the_change_back_in_line[host]
    1 failed, 3 passed, 66 deselected in 8.06s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts" -p no:randomly 2>&1 | grep -E '^FAILED|passed|failed' | head -5
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_land_pr.py::test_a_red_check_puts_the_change_back_in_line[https://github.com/o/r/actions/runs/5/job/6]
    1 failed, 3 passed, 66 deselected in 8.05s

### Call 56

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "red_check_puts or github_tracker_s_rule" -p no:randomly 2>&1 | tail -1; git diff plugins/factory/scripts/landing.py | head -80
Exit: 0
Stages: 0 0
Output:
    +# The longest link a red attempt names (688), as the GitHub tracker's `LINK_MAX`.
    +LINK_MAX = 500
    +
    +
    +def _safe_link(value: object) -> str | None:
    +    """`value` when it is a plain `https://` address of at most `LINK_MAX` characters, with no
    +    whitespace or control character, else None (688): a host's own tracker may give any text, and
    +    a red attempt is a vouched record an agent reads, where a link must never add a line. A copy
    +    of the GitHub tracker's `safe_link()`, pinned to it by `tests/test_land_pr.py`. Pure."""
    +    if not isinstance(value, str) or not value.startswith("https://") or len(value) > LINK_MAX:
    +        return None
    +    if any(c.isspace() or not c.isprintable() for c in value):
    +        return None
    +    return value
    +
    +
     # ---------------------------------------------------------------- landing directly (686)
     #
     # A train begun on the person's `yes, land directly` (`way: direct` in its state) closes each

### Call 57

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_pr.py"); t = p.read_text()
    anchor = '''@pytest.mark.parametrize(
        "value",
        [JOB_LINK, FORGED,'''
    new = '''def test_a_train_killed_between_the_red_s_two_writes_keeps_the_red(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """688 (2026-12-30-34): killed once `_pr_red()` has recorded the change `live` and before its
        FAIL attempt is written, the next run goes back to close, reads the same red check, writes the
        FAIL and names the patch, pushing nothing and running no gate."""
        tree, root, pr = _gated_proposed(tmp_path, fake, remote, capsys)
        lint = _run_of("lint", "FAILURE") | {"detailsUrl": JOB_LINK}
        fake.pr(pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), lint])
        real, done = factory.landing._pr_red_attempt, []

        def killed(*args, **more):
            if not done:
                done.append(args)
                raise KeyboardInterrupt("killed")
            return real(*args, **more)

        monkeypatch.setattr(factory.landing, "_pr_red_attempt", killed)
        with pytest.raises(KeyboardInterrupt):
            _close(_to(root, capsys), capsys)
        capsys.readouterr()
        assert factory.run_records.member_state(factory.read_train(root), tree.name) == "live"
        assert not factory.land_gate_path(_folder(tree), 1).read_text("utf-8").startswith("GATE: FAIL")
        before = _git(remote, "for-each-ref"), json.dumps(fake()["prs"]), _ran(tmp_path)
        calls = _spy(monkeypatch)
        reading = _to(root, capsys)
        assert (reading["next"], reading["change"]) == ("close", tree.name), reading
        code, out = _close(reading, capsys)
        assert code == 0 and out["state"] == "red" and out["checks"]["lint"] == "failing", out
        text = _gate_text(tree)
        assert text.startswith("GATE: FAIL\\n") and f"\\n    lint: failing, {JOB_LINK}\\n" in text, text
        assert factory.vouched(tree, _folder(tree), factory.land_gate_path(_folder(tree), 1))
        reading = _to(root, capsys, "patch", "eject", "stop")
        assert (reading["next"], reading["change"]) == ("patch", tree.name), reading
        assert (_git(remote, "for-each-ref"), json.dumps(fake()["prs"]), _ran(tmp_path)) == before
        assert not [c for c in calls if c[0] == "close" and "--check" not in c], calls


    '''
    assert t.count(anchor) == 1; t = t.replace(anchor, new + anchor)

    old = '''@pytest.mark.parametrize("lint", ["FAILURE", "missing"])
    def test_a_merge_past_a_named_check_is_never_finished(tmp_path, fake, remote, capsys, lint) -> None:
        """708 R7: open, with a check still going, it waits; merged with a named check failing or
        missing, the train stops naming each check's state and `/sdlc:close <NNN>`, and finishes
        nothing; merged with both passing, it lands `gate=pr`."""'''
    new = '''@pytest.mark.parametrize("lint", ["FAILURE", "missing", "unknown"])
    def test_a_merge_past_a_named_check_is_never_finished(tmp_path, fake, remote, capsys, lint) -> None:
        """708 R7: open, with a check still going, it waits; merged with a named check failing,
        missing or `unknown` (688: its head not the commit close pushed), the train stops naming each
        check's state and `/sdlc:close <NNN>`, and finishes nothing; merged with both passing on the
        pushed head, it lands `gate=pr`."""'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    _merge(tmp_path, remote, fake, tree.name)
        rollup = [_run_of("check", "SUCCESS")] + ([_run_of("lint", lint)] if lint != "missing" else [])
        fake.pr(pr["number"], statusCheckRollup=rollup)
        code, out = _close(_to(root, capsys), capsys)
        state = "failing" if lint == "FAILURE" else "missing"
        assert code == 1 and f"check passing, lint {state}" in out["refusals"][0], out'''
    new = '''    _merge(tmp_path, remote, fake, tree.name)
        pushed = next(p for p in fake()["prs"] if p["number"] == pr["number"])["headRefOid"]
        if lint == "unknown":
            rollup = [_run_of("check", "SUCCESS"), _run_of("lint", "SUCCESS")]
            fake.pr(pr["number"], statusCheckRollup=rollup, headRefOid="b" * 40)
        else:
            rollup = [_run_of("check", "SUCCESS")] + ([_run_of("lint", lint)] if lint == "FAILURE" else [])
            fake.pr(pr["number"], statusCheckRollup=rollup)
        code, out = _close(_to(root, capsys), capsys)
        said = {"FAILURE": "check passing, lint failing", "missing": "check passing, lint missing",
                "unknown": "check unknown, lint unknown"}[lint]  # fmt: skip
        assert code == 1 and said in out["refusals"][0], out'''
    assert t.count(old) == 1; t = t.replace(old, new)
    old = '''    fake.pr(
            pr["number"], statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "SUCCESS")]
        )
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "merged" and not tree.exists(), out'''
    new = '''    fake.pr(
            pr["number"],
            statusCheckRollup=[_run_of("check", "SUCCESS"), _run_of("lint", "SUCCESS")],
            headRefOid=pushed,
        )
        code, out = _close(_to(root, capsys), capsys)
        assert code == 0 and out["state"] == "merged" and not tree.exists(), out'''
    assert t.count(old) == 1; t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev ruff format tests/test_land_pr.py >/dev/null; uv run --group dev ruff check tests/test_land_pr.py; uv run --group dev pytest -q tests/test_land_pr.py -k "merge_past_a_named or killed_between" -p no:randomly 2>&1 | grep -E '^E  |^FAILED|passed|failed' | head
Exit: 0
Stages: 0 0 0
Output:
    All checks passed!
    4 passed, 68 deselected in 10.96s
    [This command modified 1 file you've previously read: tests/test_land_pr.py. Call Read before editing.]

### Call 58

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "killed_between" -p no:randomly 2>&1 | grep -E '^E  |^>|passed|failed' | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 71 deselected in 2.64s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "killed_between" -p no:randomly 2>&1 | grep -E '^E  |^>|passed|failed' | head -6
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 71 deselected in 2.44s

### Call 60

Command:
    grep -n 'reproposes' plugins/factory/scripts/*.py scripts/run_records.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:4008:    stale stops for `/sdlc:close NNN` (588). A change put back on a red check (`reproposes`, 708
    plugins/factory/scripts/landing.py:4018:    again = bool(mine.get("reproposes"))
    plugins/factory/scripts/landing.py:4039:        mine.pop("reproposes", None)
    plugins/factory/scripts/landing.py:4057:    mine.pop("reproposes", None)
    plugins/factory/scripts/landing.py:4137:    `live` with its pull request under `reproposes`, a train write alone; then a FAIL attempt,
    plugins/factory/scripts/landing.py:4149:    mine["reproposes"] = {**pr, "checks": checks}
    plugins/factory/scripts/train.py:1233:        pull request is open (`reproposes`, 708 R10) is never put back: the train stops instead."""
    plugins/factory/scripts/train.py:1234:        if open_pr := state["changes"][name].get("reproposes"):
    plugins/factory/scripts/train.py:2735:    if name is not None and (open_pr := state["changes"][name].get("reproposes")):
    plugins/factory/scripts/train.py:2837:    reopened = [n for n in train_live(state) if state["changes"][n].get("reproposes")]
    plugins/factory/scripts/train.py:2871:        {"change": n, "number": state["changes"][n]["reproposes"].get("number"),
    scripts/run_records.py:1711:        # A named check red on its open pull request (708 R8): back in line, `reproposes` kept.

### Call 61

Command:
    sed -n 4000,4065p plugins/factory/scripts/landing.py
Exit: 0
Output:
            return stop(why)
        commits = _own_commits(root, state["base"])
        mine["proposing"] = True
        factory.train.write_train(main, state)
        code, closed, said = factory._sdlc(["close", num, *flags], main)
        if code or (closed or {}).get("state") != "proposed":
            why = "; ".join((closed or {}).get("refusals") or []) or said.strip()[-300:]
            return factory.emit({"change": name, "refusals": [why or f"close exited {code}"],
                                 "way_on": _way_on(num)}, 1)  # fmt: skip
        mine["proposed"] = {**_proposal(closed), "commits": commits}
        mine.pop("proposing", None)
        mine.pop("reproposes", None)
        factory.train.write_train(main, state)
        return factory.emit({"change": name, "state": "proposed", "pr": closed.get("pr"),
                             "next": closed.get("next"), "done": closed.get("done") or []})  # fmt: skip


    def _own_commits(tree: Path, base: str) -> int:
        """How many commits the change's branch holds past the base branch: what close proposes."""
        count = factory._git(tree, "rev-list", "--count", f"refs/heads/{base}..HEAD")

### Call 62

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "killed_between" -p no:randomly 2>&1 | grep -E '^E  |^>|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    >       assert code == 0 and out["state"] == "red" and out["checks"]["lint"] == "failing", out
    E       AssertionError: {'change': '001-aa', 'state': 'waiting'}
    E       assert (0 == 0 and 'waiting' == 'red'
    E
    E         - red
    E         + waiting)

### Call 63

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "killed_between" -p no:randomly 2>&1 | tail -1; grep -n 'gate != "passed"' plugins/factory/scripts/landing.py
Exit: 0
Output:
    1 passed, 71 deselected in 2.39s
    4110:    if pr_gated(root, state) and gate != "passed":

### Call 64

Command:
    uv run --group dev pytest -q tests/test_land_pr.py -k "merge_past_a_named" -p no:randomly 2>&1 | grep -E '^E   |^FAILED|passed|failed' | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py..., 'location': 'https://github.com/o/r/issues/1', 'closed_because': 'its pull request has merged
    E       assert (0 == 1)
    E       AssertionError: {'change': '001-aa', 'main_checkout': '<tmp>/pytest-of-<user>/py.... `sdlc.py close 001 --unrecorded` archives it and removes its worktree and branch, and says so
    E       assert (1 == 1 and 'check unknown, lint unknown' in '#1001 merged with bbbbbbbbbb as its head, not a7e2ffe1dd, the commit close pushed, so release, the retrospective and ...changed. `sdlc.py close 001 --unrecorded` archives it and r
    FAILED tests/test_land_pr.py::test_a_merge_past_a_named_check_is_never_finished[missing]
    FAILED tests/test_land_pr.py::test_a_merge_past_a_named_check_is_never_finished[unknown]

### Call 65

Command:
    uv run --group dev pytest -q tests/test_land_pr.py tests/test_land_direct_train.py tests/test_modules.py tests/test_windows.py -n "${SDLC_CPUS:-1}" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 97%]
    ..................                                                       [100%]
    738 passed in 208.19s (0:03:28)

### Call 66

Command:
    git grep -n 'changes_requested, checks' -- docs README.md plugins scripts; git grep -n '`pr_gate`' -- docs README.md plugins/factory/README.md | head; git grep -n 'way_refusal\|way direct.*agent' -- docs README.md plugins scripts | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:656:  head, sha, approvals, approved, changes_requested, checks, check_runs, check_links, mergeable,
    scripts/trackers/github.py:431:        state, head, sha, approvals, approved, changes_requested, checks, check_runs, check_links,
    docs/REFERENCE.md:595:  the commit close pushed), and `pr_gate`: `passed` only when every one is passing, `red` when one is
    plugins/factory/README.md:285:  pr-check's `required checks` must be `met` first; at `wait`, close's `pr_gate` decides, a merge
    plugins/factory/scripts/train.py:764:    `yes, land directly` with `--way direct`, each change then landed directly (`way_refusal()`,
    plugins/factory/scripts/train.py:868:    if way and (why := way_refusal(main, idents, by)):
    plugins/factory/scripts/train.py:993:def way_refusal(main: Path, idents: list[str], by: str) -> str | None:

### Call 67

Command:
    sed -n 755,775p plugins/factory/scripts/train.py; sed -n 280,290p plugins/factory/README.md; git grep -n "Scope: pr\b\|Scope: pr\`" -- docs plugins/factory/README.md | head; git grep -n 'land-check --asking\|asking_refusal' -- skills plugins/factory/skills | head
Exit: 0
Stages: 0 0
Output:
        (`landing.accept_due()`, 632 R3). The plain
        reading names the step the skill takes next and the change it is for, writing the state file
        alone: `commit` (`land <NNN> --by`, after `before`'s `accept` or `cases`), `stack` (`resolve
        <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
        train-resolve`, then `resolve --continue`, the agent skipped when `replayed` or `retried`),
        `gate` (`gate <NNN> --land`, at the tip or a bisected prefix), `eject` (`train --eject <NNN>`,
      named, or about a teammate's commits to fold, stops it for `/sdlc:close NNN`. `train --eject`
      refuses a proposed change, and `train --stop` leaves it as it is, for `/sdlc:close NNN`. Where
      the base branch also names `[git] pr_checks` (708, `landing.pr_gated()`), those checks on each
      pull request are the landing's gate: the tip runs the leak scan and `[commands] pr_rest` in
      `check`'s place (`Scope: pr_rest`, bisected by itself), never `check`, a reuse or `land_remote`;
      pr-check's `required checks` must be `met` first; at `wait`, close's `pr_gate` decides, a merge
      finished only at `passed`; a red check puts the change back `live` with its pull request kept
      (`reproposes`) and a vouched `Scope: pr` FAIL in its gate record, which a person's or a
      self-approving batch's train patches in place and close itself proposes again to the same pull
      request, while autopilot's, or a halted round, stops, never putting back a change whose pull
      request is open; and it lands `gate=pr`. The holds a change releases are reported once it is
    docs/REFERENCE.md:598:- **A red check** puts the change back in line, its pull request open: a `Scope: pr` FAIL naming
    plugins/factory/README.md:287:  (`reproposes`) and a vouched `Scope: pr` FAIL in its gate record, which a person's or a
    plugins/factory/skills/land/SKILL.md:205:`land-check --asking`'s `preview` (`shown`, led by what changed since, cut by the script), as

### Call 68

Command:
    sed -n 1,60p plugins/factory/scripts/train.py | grep -n 'agent\|refus' ; grep -n 'agent_refusal\|way_refusal\|by_refusal' plugins/factory/README.md docs/*.md tests/test_modules.py | head
Exit: 0
Stages: 1 0
Output:
    18:`MERGE_EVERY` seconds for up to `MERGE_WAIT`, then stops at, exit 0; `--eject` refuses it and
    38:(`_settle_call()`), never by the agent, which only rules. Beside its ruling it may add a change
    39:that became ready since the train began (604): checked (`addition_refusal()`), joined on top, where
    41:for the next landing, or refused; one refused before its commit leaves the train (`_unjoin()`).

### Call 69

Command:
    git log --all --diff-filter=A --name-only --format= -- '.sdlc/work/*/entries.md' | head -5; grep -n 'def held_entries' -A30 scripts/sdlc.py | head -50
Exit: 0
Stages: 0 0
Output:
    8026-        line = raw.rstrip("\n")
    8027-        if FENCE_RE.match(line):
    8028-            fenced = not fenced
    8029-        if fenced and seen:
    8030-            continue
    8031-        if line.startswith("## "):
    8032-            heading = _heading_entry(line)
    8033-            if heading is None:
    8034-                out["problems"].append(
    8035-                    f"line {n}: a `## ` line that isn't an entry's heading: write "
    8036-                    "`## [<id>] [<kind>] <title>`, or fence it"
    8037-                )
    8038-            elif heading["id"] in out["ids"]:
    8039-                out["problems"].append(
    8040-                    f"line {n}: {heading['id']} is held twice: keep one, or take a new id from "
    8041-                    "`next-entry`"
    8042-                )
    8043-            else:
    8044-                out["ids"].append(heading["id"])
    8045-            seen = True

### Call 70

Command:
    git log --all --format=%H -1 -- .sdlc/work/708-pr-landing-remote-check-is-the-gate/entries.md | xargs -I{} git show {}^:.sdlc/work/708-pr-landing-remote-check-is-the-gate/entries.md 2>/dev/null | head -20; grep -rn 'Nits taken in\|taken in' scripts/sdlc.py scripts/closing.py | head -5
Exit: 0
Stages: 0 0
Output:
    Left undone by 708-pr-landing-remote-check-is-the-gate, carried forward when it landed: `landing._pr_red()` writes the member back to `live` (with `reproposes`) before it writes the `Scope: pr` FAIL. A process killed between the two leaves
    See .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md in its commit.
    Raised 2026-12-30.

    ## [2026-12-30-35] [idea] Keep each failing check's own link in a red pull-request attempt

    Left undone by 708-pr-landing-remote-check-is-the-gate, carried forward when it landed: GitHub's rollup gives each check run its own `detailsUrl`, but `check_runs()` keeps only the word, so the red attempt names `<pr url>/checks` for every
    See .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md in its commit.
    Raised 2026-12-30.

    ## [2026-12-30-36] [nit] Add `unknown` to the merged-past parametrization

    Left undone by 708-pr-landing-remote-check-is-the-gate, filed as a nit when it landed: R7's `unknown` word on a merged pull request (head not the commit close pushed) is covered by `pr_gate()`'s pure test alone; the train's merged-past test
    See .sdlc/work/708-pr-landing-remote-check-is-the-gate/notes.md in its commit.
    scripts/sdlc.py:4495:    `idea:` or `fixes:` line) and the one that takes it on a `Nits taken in:` or held `Retire`
    scripts/sdlc.py:14452:# `Nits taken in:` line (`TAKEN_RE`) in one of these sections. Copies of `factory.py`'s reader
    scripts/sdlc.py:14456:TAKEN_RE = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?nits taken in:(?:\*\*)?(.*)$", re.IGNORECASE)
    scripts/sdlc.py:14457:# An indented line that starts a list item of its own: never a `Nits taken in:` line's wrap.
    scripts/sdlc.py:14462:    """The text of `text`'s `Nits taken in:` lines after the colon, each with the lines that

### Call 71

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1 && git status --short
Exit: 0
Output:
    All checks passed!
    530 files already formatted
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M scripts/closing.py
     M scripts/trackers/github.py
     M tests/test_archive.py
     M tests/test_land.py
     M tests/test_land_direct_train.py
     M tests/test_land_pr.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/

### Call 72

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 688 2>&1 | tail -30
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/688-pr-landing-follow-ups/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 73

Command:
    ls .sdlc/work/688-pr-landing-follow-ups/build/ 2>/dev/null; ls -t .sdlc/work/688-pr-landing-follow-ups/runs/ | head; git status --short | head -3
Exit: 0
Stages: 0 0
Output:
    owed.md
    machine-use.jsonl
    builder.sessions
    session-start.jsonl
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md

### Call 74

Command:
    cat .sdlc/work/688-pr-landing-follow-ups/build/owed.md | head -20; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 688 2>&1 | head -10
Exit: 0
Stages: 0 0
Output:
    [31m[bat error][0m: '.sdlc/work/688-pr-landing-follow-ups/build/owed.md': No such file or directory (os error 2)
    688-pr-landing-follow-ups: this code already passed an earlier check (2026-12-30T12:09:07Z), which the round's snapshot takes as its gate; nothing ran

