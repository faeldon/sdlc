# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b15f35a5-cf11-4e9d-9917-7f8e5699d352
Task: build

### Call 1

Command:
    ls .sdlc/work/511-checks-know-their-base/ && cat .sdlc/work/511-checks-know-their-base/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **`sdlc.py` reading `TRAIN_STATE` itself.** This would give core a second reason to read the factory's train, for a value the factory already has in hand. `--base` keeps core unaware of trains and works for any caller.
    - **Deriving the change's own commits from history** (the first commit that touches its folder, or commits by message). A change built by hand has no marked first commit, and an interactive rebase breaks any rule of that kind.
    - **Reusing `SDLC_FORK`.** It is the round check's merge base, stripped by `child_env()` from every other child, and the merge base is exactly the value that is wrong as stacked. One name per meaning.
    - **Refusing a `merge-base` check, or reporting it from `vet`.** The intent's constraint forbids refusing, and `vet --strict` refuses on anything it reports.
    - **Rewriting the open changes' `checks.md` here.** Each folder lives on its own branch. Those changes see the warning when their checks are listed, and stay correct while they land alone or first.

    ## Verification

    - `uv run --group dev pytest tests/test_acceptance.py -q`: green, including the R1–R3 and R6 tests.
    - `uv run --group dev pytest tests/test_train.py -q -k "SDLC_BASE or sdlc_base or merge_base"`: R5's two runs. One lands both changes; the other ejects change 2 with `acceptance checks failed`.
    - `uv run --group dev pytest tests/test_land.py tests/test_factory_loop.py -q`: R7 and R8, with every `tests/prompts/approve*.txt` unchanged.
    - `uv run --group dev pytest -q -m portable`: what CI's Windows job runs, green.
    - `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict`, all green (R12).
    - `uv run --quiet --script scripts/sdlc.py accept NNN` from the change's worktree: the JSON's `base` is `git merge-base main HEAD`'s sha, and `warnings` is `[]` for this change's own checks.
    - The person's, optional: in a real batch of two where the second change's check names `"$SDLC_BASE"`, watch the train's stacked `accept` pass, and see that the landing question's details for a change whose check names `merge-base` show the

    ?? .sdlc/work/511-checks-know-their-base/
    483aa447 Close 506-status-leaves-out-taken-nits
    3e993046 Status leaves out the nits an open change already takes
    9248798b Close 505-tests-nits-from-502

### Call 2

Command:
    grep -n "def acceptance\|def cmd_accept\|def cmd_checks\|def _hand_paths\|\"accept\"\|'accept'\|def host_env\|def _checks_part\|warnings" scripts/sdlc.py | head -60; wc -l scripts/sdlc.py
Exit: 0
Output:
    914:        warnings.append(ignored_message(root))
    917:        warnings.append(ignores_message(ignores))
    919:        warnings.append(f"git.base: {trunk_refusal(home, None)}")
    953:        "warnings": warnings,
    1161:def host_env(
    1886:def acceptance(folder: Path) -> dict:
    3759:def cmd_checks(root: Path, ident: str) -> int:
    3837:def cmd_accept(root: Path, ident: str) -> int:
    3897:    "accept",
    3921:def _hand_paths(checkout: Path, trunk: str) -> tuple[str | None, list[str]]:
    10688:    warnings = [
    10697:        warnings.append(f"these seeds wait on each other, so none will come up: {names}")
    10708:    return {"items": items, "done_milestones": done, "warnings": warnings, "themes": themes,
    12461:    cfg, warnings, parsed = load_config(root)
    12482:            "ok" if parsed and not warnings else "warn",
    12483:            "; ".join(warnings) or f"{HOST_DIR}/config.toml parses",
    14117:    if nxt and (nxt["items"] or nxt["themes"] or nxt["done_milestones"] or nxt["warnings"]):
    14171:        for w in nxt["warnings"]:
    14308:        print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
       14484 scripts/sdlc.py

### Call 3

Command:
    grep -n "def _accept_attempt\|def cmd_accept\|def cmd_precheck\|def _sdlc\b\|def _sdlc(\|irreversible\|def train_names\|\"accept\"" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py plugins/factory/scripts/train.py | head -60
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1395:        add("irreversible", f"touches irreversible paths: {', '.join(risk['irreversible'][:5])}")
    plugins/factory/scripts/landing.py:1397:        missing = unrecovered(risk["irreversible"], recover)
    plugins/factory/scripts/landing.py:1404:        quoted = covering_none(risk["irreversible"], recover)
    plugins/factory/scripts/landing.py:1409:                + f" covers none of the irreversible paths, leaving {len(missing)} with no How to "
    plugins/factory/scripts/landing.py:2026:    out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
    plugins/factory/scripts/landing.py:2071:def cmd_precheck(root: Path, ident: str) -> int:
    plugins/factory/scripts/landing.py:2122:            root, machine, folder.name, "accept", "normal", step="precheck", record=folder
    plugins/factory/scripts/landing.py:2483:        out["before"].append("accept")
    plugins/factory/scripts/landing.py:2527:        if "accept" in ready_["before"]:
    plugins/factory/scripts/landing.py:2580:        if "accept" in ready_["before"]:
    plugins/factory/scripts/landing.py:3448:           "resolved": resolved, "gate": gate, "accept": accept,
    plugins/factory/scripts/landing.py:3468:        out["next"] = "accept"
    plugins/factory/scripts/train.py:249:def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:
    plugins/factory/scripts/train.py:773:        if verdict["next"] == "accept":
    plugins/factory/scripts/train.py:1487:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    plugins/factory/scripts/train.py:1503:    "accept": (("accept", "{change}"),),
    plugins/factory/scripts/train.py:1522:RUN_STOPS = ("accept", "stop", "reask")
    plugins/factory/scripts/train.py:1653:    if nxt == "accept":
    plugins/factory/scripts/train.py:1804:    if result["code"] and result["argv"][0] not in ("gate", "accept"):
    plugins/factory/scripts/train.py:1908:                failed = result["code"] and result["argv"][0] not in ("gate", "accept")

### Call 4

Command:
    sed -n 1860,1990p scripts/sdlc.py && sed -n 3755,3960p scripts/sdlc.py && sed -n 1155,1200p scripts/sdlc.py
Exit: 0
Output:
            return out
        flavour = ntpath if (os.name if platform is None else platform) == "nt" else posixpath

        def norm(path: str) -> str:
            return flavour.normcase(flavour.normpath(path))

        own = norm(prefix)
        under = own.rstrip(flavour.sep) + flavour.sep

        def named(name: str) -> list[str]:
            if flavour is ntpath:
                return [k for k in out if k.upper() == name]
            return [name] if name in out else []

        for key in named("VIRTUAL_ENV"):
            if out[key] and norm(out[key]) == own:
                del out[key]
        for key in named("PATH"):
            kept = [
                p

### Call 5

Command:
    sed -n 10975,11100p plugins/factory/scripts/factory.py && sed -n 10675,10740p plugins/factory/scripts/factory.py
Exit: 0
Output:
        _, based, said = _sdlc(["base", name], root)
        action = (based or {}).get("action")
        if based is None:
            return "refused", None, f"sdlc.py base didn't run: {said.strip()[-500:]}"
        if action in ("current", "fast-forwarded", "rebased"):
            return action, based.get("undo"), None
        reason = str(based.get("reason") or said).strip()
        if not based.get("resolvable"):
            return "refused", None, f"sdlc.py base refused: {reason[-500:]}"
        _, resolved, said = _sdlc(["resolve", name], root)
        state = (resolved or {}).get("state")
        if state in ("clean", "current"):
            return "resolved", resolved.get("undo"), None
        if state != "conflict":
            why = (resolved or {}).get("reason") or said
            return "refused", None, f"sdlc.py resolve refused: {str(why).strip()[-500:]}"
        files = ", ".join(resolved.get("conflicted") or [])
        way = (
            f"{name} conflicts with {base or 'the base branch'} in {files}: left as it was, for the "
            "person to resolve with /sdlc:ship from its worktree, or sdlc.py resolve"

### Call 6

Command:
    sed -n 230,300p plugins/factory/scripts/train.py && grep -n "\"on\"\|\['on'\]\|stacking" plugins/factory/scripts/train.py | head -60
Exit: 0
Output:
        mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    246:    return bool(mine.get("stacked")) and onto is not None and mine.get("on") == onto
    298:    """A stack that finished: the change sits on what it was stacking onto."""
    299:    mine["on"], mine["stacking"] = mine["stacking"], None
    519:            r["change"]: {"worktree": r["worktree"], "pre": None, "on": None, "stacked": None,
    520:                          "stacking": None, "landed": None, "ejected": None, "failed": None,
    664:            n: {k: c.get(k) for k in ("pre", "on", "stacked", "landed", "ejected", "failed")}
    720:            mine["on"] = factory._git(tree, "merge-base", f"refs/heads/{base}", head)
    735:            if mine.get("on") == onto and not mine.get("stacked"):
    1129:    stacking (no `runs/land-resolved`, no `conflict` or `replayed` in its entry); and the newest
    1418:    mine.update(ejected=reason, stacked=None, stacking=None, fault=None, fault_cause=None,
    2128:        if not mine.get("on"):
    2140:        if mine["on"] == onto:
    2142:            mine["stacked"], mine["stacking"] = head, None
    2148:        mine["stacking"], mine["retried"] = onto, None  # a fresh rebase resolves afresh (400 R10)
    2150:        done, files = _rebase_settling(root, onto, mine["on"], env)
    2153:            mine["stacking"] = None
    2157:                f"stacking it onto {onto[:12]} failed: run git status in its worktree to see why, "
    2317:            named[1]["stacking"] = None
    2325:    if named is not None and named[1].get("stacking"):

### Call 7

Command:
    sed -n 700,760p plugins/factory/scripts/train.py && sed -n 2110,2170p plugins/factory/scripts/train.py
Exit: 0
Output:
            if done.returncode and not files:
                factory._git(root, "rebase", "--abort")
                mine["stacking"] = None
                write_train(root, state)
                why = f"git rebase --onto {onto[:12]} failed: {done.stderr.strip()[-300:]}"
                plain = (
                    f"stacking it onto {onto[:12]} failed: run git status in its worktree to see why, "
                    f"then rerun /sdlc-factory:land {num}"
                )
                return factory.landing._land_refused(root, folder, {}, why, plain)
            if files:
                # What each side held, read as the rebase stops, before any agent can stage (289 R3).
                mine["conflict"] = _conflict_stages(root)
                mine["replayed"] = _replay(root, folder, mine)
                write_train(root, state)
                factory._record_land(root, folder, "stack")
                return factory.emit({"change": folder.name, "state": "conflict", "conflicted": files,
                             "onto": onto, "round": factory.land_round(folder)})  # fmt: skip
            _stacked_now(root, folder, state, mine)
            factory._record_land(root, folder, "stack")

### Call 8

Command:
    grep -n "def land_parts\|def land_signals\|def _checks_now\|Acceptance checks\|\"checks\"\|'checks'" plugins/factory/scripts/landing.py | head -40 && sed -n 2071,2160p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """Whether `findings.md`'s note, before its first finding, holds a line `line_re` reads."""
        path = folder / "findings.md"
        for line in path.read_text(encoding="utf-8").splitlines() if path.is_file() else []:
            if line.startswith("## "):
                break
            if line_re.match(line.strip()):
                return True
        return False


    def _unreviewed_at_test(root: Path, folder: Path, cfg: dict) -> list[str] | None:
        """`land_unreviewed()` for a change at `stage: test`, before any landing rebase can move a
        file, or one `sdlc.py ship` stamped `shipped` before its commit failed (277): with no commit
        made, no rebase has moved anything either, so a rerun reads what the first attempt read.
        Nothing for one already landed, its commit made."""
        stage = factory.run_records.frontmatter((folder / "intent.md").read_text(encoding="utf-8")).get(
            "stage"
        )
        if stage == "test" or (stage == "shipped" and factory._commit_failed(root, folder)):
            return land_unreviewed(root, folder, cfg)

### Call 9

Command:
    sed -n 628,700p plugins/factory/scripts/landing.py && sed -n 850,880p plugins/factory/scripts/landing.py && sed -n 1346,1365p plugins/factory/scripts/landing.py && sed -n 1460,1475p plugins/factory/scripts/landing.py && sed -n 1973,1985p plugins/factory/scripts/landing.py
Exit: 0
Output:
            add("checks", f"acceptance checks to run: {n}")
        if n := len(parts["person"]):
            add("person", f"person's steps to run or confirm: {n}")
        # The approver's notes, which only the person's yes records as seen (465 R3): a batch holding
        # one never passes itself.
        if n := len(parts.get("shown") or []):
            add("shown", f"notes to see at landing: {n}")
    def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
        """Each acceptance check as `sdlc.py preflight` gives it (`acceptance()`, the parser `sdlc.py
        accept` runs them with), `name` and `command`; or why they can't be read."""
        pre, said = _preflight(folder, tree)
        if pre is None:
            return [], f"preflight couldn't be read: {said.strip()[-300:]}"
        part = pre.get("checks") or {}
        if part.get("problems"):
            return [], "; ".join(part["problems"])
        return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None


    # The approver's judgement of a changed `checks.md`, `build/land-<n>.checks.md`: the first line,

### Call 10

Command:
    grep -rn "\"command\": \|'command': " tests/test_acceptance.py tests/test_land.py tests/test_sdlc.py | head -20; grep -rln "acceptance(" tests | head; ls tests | head -80
Exit: 0
Output:
    test_nits.py
    test_nothing_local.py
    test_output_checks.py
    test_patch_round.py
    test_playbook.py
    test_preflight.py
    test_prompt_paths.py
    test_prompts.py
    test_push.py
    test_readiness.py
    test_records_ledger.py
    test_register_lands.py
    test_registry.py
    test_release_units.py
    test_release.py
    test_resolve.py
    test_retro_hosts.py
    test_retro.py
    test_risk.py
    test_round_gate.py

### Call 11

Command:
    sed -n 9490,9600p plugins/factory/scripts/factory.py; grep -n "irreversible" plugins/factory/prompts/*.md | head; ls tests/prompts | grep approve
Exit: 0
Output:
            if NO_REASON in state["problems"]:
                return prompt_part("mend", "reason"), folder / "decision.md", False
            risky = [p[len(NO_RISK) + 2 :] for p in state["problems"] if p.startswith(NO_RISK)]
    plugins/factory/prompts/approve.md:40:## irreversible
    plugins/factory/prompts/approve.md:42:The diff touches irreversible paths ([review] irreversible on ${base}): ${touched}. A revert won't undo what they reach: for each, or each group, one `- RECOVER: <path or glob>: <the way back>` line, it
    plugins/factory/prompts/orienting.md:88:- The change's nature: a sensitive or irreversible path, a migration, anything hard to undo tends
    approve-autopilot.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-directed.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-person.txt
    approve-stuck.txt
    approve-untestable.txt
    approve-upgraded.txt
    approve.txt
    mend-approver.txt

### Call 12

Command:
    cat plugins/factory/prompts/approve.md; grep -n "irreversible\|def test_\|approve" tests/test_prompts.py | head -60
Exit: 0
Output:
    578:        c, "approve", _reviewed(2, next="approve"), "approver"
    611:def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    618:def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    630:def test_every_recorded_copy_is_a_case() -> None:
    669:    "approved these versions in decisions.md",
    671:    "don't name the version the person approved",
    678:def test_no_prompt_prose_in_the_script() -> None:
    685:def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    758:def test_a_prompt_file_that_doesnt_match_is_refused(
    780:def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    791:def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    800:def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    815:def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    829:def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    842:def test_prompt_files_hold_no_path() -> None:
    853:def test_the_factory_readme_names_the_prompts_folder() -> None:
    859:# ---------------------------------------------------------------- the versions a person approved
    863:def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    867:    assert "D1 approved version fig-v12" in told, told
    887:def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:

### Call 13

Command:
    sed -n 60,140p tests/test_prompts.py && sed -n 595,760p tests/test_prompts.py
Exit: 0
Output:
                     ["checkout", "-q", "-b", NAME]):  # fmt: skip
            subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
        return root


    @needs_files
    @pytest.mark.parametrize(
        "name, old, new, why",
        [
            ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
            ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
            ("build", "build round ${round} to the spec", "build round ${rounds} to", "${rounds}"),
            ("common", "check ${ident}`", "check`", "${ident}"),
            ("build", "Build it: plan.md", "Build it: $5 plan.md", "$"),
        ],
        ids=["missing-part", "extra-part", "unfilled-placeholder", "unnamed-placeholder", "stray-$"],
    )
    def test_a_prompt_file_that_doesnt_match_is_refused(
        tmp_path, monkeypatch, capsys, name, old, new, why
    ) -> None:

### Call 14

Command:
    grep -n "def _three\|def drive_train\|checks.md\|acceptance checks failed" tests/test_train.py tests/factory_helpers.py | head -40; grep -n "PROMPT_PARTS" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    tests/test_train.py:3145:    (_folder(tree) / "checks.md").write_text(
    tests/test_train.py:3967:    """Write the change's `checks.md`, one `## ` check per (name, command)."""
    tests/test_train.py:3969:    path = _folder(tree) / "checks.md"
    tests/test_train.py:3988:    """185 R1: `--begin` records each change's `checks_sha` (its `checks.md`'s sha256, or null
    tests/test_train.py:4081:    assert "acceptance checks failed" in stopped["reason"], stopped
    tests/test_train.py:4091:    at `accept`, saying `checks.md` changed and naming the command and why; no approver runs,
    tests/test_train.py:4102:    assert "checks.md changed since the yes" in reason and "rm -f bb.txt" in reason, reason
    tests/test_train.py:4113:    """A change in a landing round whose `checks.md` changed since the yes to hold `current`,
    tests/test_train.py:4162:    assert said in found["why"] and "checks.md changed since the yes" in found["why"], found
    tests/test_train.py:4185:    """185 R9: a reading names `accept` cleared as approved; `checks.md` is edited before the loop
    tests/test_train.py:4202:    assert "checks.md changed since the yes" in stopped["reason"], stopped
    tests/test_train.py:4209:    assert "checks.md changed since the yes" in stopped["reason"], stopped
    tests/test_train.py:4217:    reply is filed in `build/land-1.checks.md` under `Judged: <sha16>`; HARMLESS, the loop runs
    tests/test_train.py:4240:    record = _git(root, "show", f"{own}:{rel}/land-1.checks.md")
    tests/test_train.py:4250:    `checks.md` still hashes to what the yes covered; no session starts."""
    tests/test_train.py:4265:    (_folder(tree) / "checks.md").unlink()  # removed after the yes: nothing left to judge
    tests/test_train.py:4267:    assert code == 1 and "checks.md is gone" in out["refusals"][0], out
    7990:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    8039:# after a context summary. A file of `PROMPTS_DIR` is one of these or a key of `PROMPT_PARTS`.
    8069:    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);

### Call 15

Command:
    sed -n 940,1010p tests/test_train.py && sed -n 1440,1480p tests/test_train.py && grep -n "def drive_train" -A40 tests/*.py | head -70
Exit: 0
Output:
    tests/train_driver.py-79-    arbiter's answer (every change dropped by default);
    tests/train_driver.py-80-    `mend(folder, n, role)` the role's reply again (a passing one by default), recorded in
    tests/train_driver.py-81-    `runs/mended` as `agent --task land-mend` records it; `reask(folder, n, role)` the reply a
    tests/train_driver.py-82-    fresh session gives when the person chose to ask it afresh (`mend`'s by default), recorded as
    tests/train_driver.py-83-    `agent --task land-reask` records it (264); `checks(folder, n)` the approver's
    tests/train_driver.py-84-    judgement of a changed `checks.md` under the `Judged:` line the script writes (`CHECKS:
    tests/train_driver.py-85-    HARMLESS` by default). A `commit` runs what the reading says
    tests/train_driver.py-86-    comes `before` it (`accept`, `cases`); an `eject` runs `--eject` whatever its cause. With
    tests/train_driver.py-87-    `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
    tests/train_driver.py-88-    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    tests/train_driver.py-89-    every reading, an `eject`'s with what `--eject` printed as `did`."""
    tests/train_driver.py-90-    if begin is not None and factory.read_train(root) is None:
    tests/train_driver.py-91-        code, out = _run(
    tests/train_driver.py-92-            capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
    tests/train_driver.py-93-        )
    tests/train_driver.py-94-        assert code == 0 and out["state"] == "begun", out
    tests/train_driver.py-95-    readings: list[dict] = []
    tests/train_driver.py-96-    for _ in range(limit):
    tests/train_driver.py-97-        code, out = _run(capsys, factory.train.cmd_train, root)
    tests/train_driver.py-98-        readings.append(out)

### Call 16

Command:
    grep -n "_hand_paths(\|def _git(\|def trunk_of\|def _trunk\b\|def _trunk(" scripts/sdlc.py | head; grep -n "^def _git(" -A25 scripts/sdlc.py | head -40
Exit: 0
Output:
    1121-    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    1122-    key = (str(root), args)
    1123-    if cls == "keep" and memo is not None and key in memo:
    1124-        return memo[key]
    1125-    if cls == "write" and _GIT_MEMO is not None:
    1126-        _GIT_MEMO.clear()
    1127-    try:
    1128-        out = subprocess.run(
    1129-            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
    1130-            env=git_env(),
    1131-        )  # fmt: skip
    1132-        answer = out.stdout.strip()
    1133-    except (subprocess.CalledProcessError, FileNotFoundError):
    1134-        answer = None
    1135-    if cls == "keep" and memo is not None:
    1136-        memo[key] = answer
    1137-    return answer
    1138-
    1139-
    1140-def _utf8_streams() -> None:

### Call 17

Command:
    sed -n 4995,5025p scripts/sdlc.py; grep -n "trunk = \|trunk=" scripts/sdlc.py | head -20; grep -n "def _git_class" -A30 scripts/sdlc.py | head -40
Exit: 0
Output:
    1052-            return "write"
    1053-        args = args[2:]
    1054-    if not args:
    1055-        return "write"
    1056-    verb, rest = args[0], args[1:]
    1057-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    1058-        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    1059-    if verb in _GIT_KEPT:
    1060-        return "keep"
    1061-    if verb in _GIT_PASSED:
    1062-        return "pass"
    1063-    if verb == "diff":
    1064-        named = rest[: rest.index("--")] if "--" in rest else rest
    1065-        revisions = [a for a in named if not a.startswith("-")]
    1066-        two = len(revisions) == 2 and not any(".." in r for r in revisions)
    1067-        return "keep" if two and "--cached" not in named else "pass"
    1068-    if (verb, *rest) in (("branch", "--show-current"), ("worktree", "list", "--porcelain")):
    1069-        return "keep"
    1070-    if verb == "tag":
    1071-        return "keep" if _tag_lists(rest) else "write"

### Call 18

Command:
    grep -n "_resolve_trunk" scripts/sdlc.py | head -5; sed -n 1,80p tests/test_acceptance.py; grep -n "^def test_\|^def _\|portable" tests/test_acceptance.py
Exit: 0
Output:
    109:def test_config_lists_the_checks_template(repo: Path, capsys) -> None:
    115:def test_the_template_itself_is_unfilled(repo: Path) -> None:
    125:def test_no_checks_file_is_no_checks(repo: Path) -> None:
    129:def test_a_good_file_lists_each_check_in_order(repo: Path) -> None:
    161:def test_checks_problem(repo: Path, text: str, why: str) -> None:
    167:def test_an_unreadable_file_is_a_problem(repo: Path) -> None:
    172:def test_check_strict_reports_them(repo: Path, monkeypatch) -> None:
    184:def test_checks_lists_and_runs_nothing(repo: Path, capsys) -> None:
    192:def test_checks_is_allowed_and_accept_never_is() -> None:
    202:def test_accept_passes_and_fails_by_exit_code(repo: Path, capsys) -> None:
    212:def test_accept_times_out(repo: Path, capsys, monkeypatch) -> None:
    221:def test_accept_timing_out_ends_its_whole_tree(repo: Path, capsys, monkeypatch) -> None:
    233:def test_accept_fails_a_check_that_dirties_the_tree(repo: Path, capsys) -> None:
    242:def test_accept_leaves_work_already_uncommitted_alone(repo: Path, capsys) -> None:
    250:def test_accept_runs_from_the_checkout_root(repo: Path, capsys, monkeypatch) -> None:
    259:def test_accept_with_no_file_passes(repo: Path, capsys) -> None:
    264:def test_accept_refuses_a_bad_file(repo: Path, capsys) -> None:
    270:def test_accept_judges_each_check_on_its_own_changes(repo: Path, capsys) -> None:
    279:def test_a_timed_out_checks_output_is_text(repo: Path, capsys, monkeypatch) -> None:
    287:def test_a_check_reading_stdin_gets_nothing_and_never_waits(repo: Path, capsys, monkeypatch):

### Call 19

Command:
    sed -n 80,300p tests/test_acceptance.py; sed -n 700,760p scripts/sdlc.py
Exit: 0
Output:
    # The one name the plugin assumes, and only when it exists: every other use of the base branch
    # reads `git.base` as resolved.
    DEFAULT_TRUNK = "main"
    TRUNK_KEY = f"[git] base in {HOST_DIR}/config.toml"


    def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
        """Why a command that moves or reads the base branch can't run here, or None. Every command
        that writes asks this before anything else, so nothing is half made on a branch that isn't
        there."""
        if not trunk:
            return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
        if _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}") is None:
            return f"base branch {trunk!r} doesn't exist here (git.base, {source}); set {TRUNK_KEY}"
        return None


    def template_path(root: Path, name: str) -> tuple[Path, str]:

### Call 20

Command:
    grep -n "checks.md\|acceptance check" docs/REFERENCE.md | head -20; grep -n "checks" skills/ship/SKILL.md | head -30; grep -n "checks.md" plugins/factory/agents/builder.md
Exit: 0
Output:
    587:is what a change's acceptance checks start as; its one example section's prompts make an untouched
    1146:0`. A card with acceptance checks says how many (`acceptance: 2`), and once the factory has run them
    1199:is landing shows the landing's track instead (its acceptance checks or cases, then ship, rebase,
    1366:A change may keep its **acceptance checks** in `.sdlc/work/NNN-slug/checks.md`: proof that only a
    1373:`precheck` runs a change's acceptance checks under the build's yes, only when every command is on the
    1434:the nits its diff touches, the issues on its `closes:` line, its acceptance checks, its earlier
    100:- **`checks`**: the change's acceptance checks, which Step 1 shows and runs.
    118:part that has one; a problem in `checks` stops Step 1, and one in `nits` is said in Step 4.
    145:green gate is evidence about what it checks and silence about everything else.
    147:**Then the change's own acceptance checks,** the `## ` sections of its `checks.md`: proof that
    149:may have touched what they check. They are `preflight`'s `checks` part from Step 0, which ran
    152:With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
    158:`checks.md` itself, which the `checks` part reports, stops here too.
    197:   Outcome), name its code and its test, with the line whose removal fails it, or its `checks.md`
    398:says, run the gate (Step 1, the acceptance checks too), and rerun Step 3 on the new diff, which
    469:Report: the commit sha and subject, which checks ran and their results, each acceptance check by
    67:   `## Evidence`: a cited command whose last run failed is a stop. A requirement a `checks.md`
    109:`.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the
    111:requirement, write the `checks.md` section instead, and say so in your report, rather than
    288:never stands in for a test the repo could run, and never goes in `checks.md`.

### Call 21

Command:
    sed -n 1360,1385p docs/REFERENCE.md; sed -n 140,162p skills/ship/SKILL.md; sed -n 104,140p plugins/factory/agents/builder.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## <What the check proves, as its name>

    <Why only a revert could fail it, in a sentence.>

    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    ````

    When the build departs from `plan.md`, update `plan.md`: a plan that no longer says what was built
    misleads the review that reads it.

    ## Decisions that aren't yours

    Some calls belong to the person, not to you: a trade-off the spec leaves open, a policy, a change
    of scope, anything the intent's constraints or the policy doc don't settle, and anything the spec
    turns out to have wrong. Don't guess at one, and don't bury it in a comment. Raise it, one line

### Call 22

Command:
    sed -n 1366,1395p plugins/factory/scripts/landing.py; grep -n "parts = \|parts\[" plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
        if risk.get("sensitive"):
            add("sensitive", f"touches sensitive paths: {', '.join(risk['sensitive'][:5])}")
        if risk.get("irreversible"):
            add("irreversible", f"touches irreversible paths: {', '.join(risk['irreversible'][:5])}")
    1416:    parts = land_parts(folder, pre, worktree, cfg)
    1417:    undone = parts["undone"]
    1468:    if n := sum(not c["passed"] for c in parts["checks"]):
    1470:    if n := len(parts["person"]):
    1480:        add("cases", said, *_cases_signals(parts["cases"]))
    1500:    if n := len(parts["nits"]):
    1576:    parts = ["each shipped with its approver's impact as shown, or the one you give"]
    1878:        elif ch in GLOBS and parts[-1].strip():
    1881:        parts[-1] += ch
    2313:    parts = land_parts(folder, pre, root, cfg)
    2315:    seeds = [u for u in parts["undone"] if "seed" in u or "bug" in u or "nit" in u]
    2317:    nits, looks = parts["nits"], parts.get("filed") or []
    2377:    if parts["undone"]:
    2380:        for item in parts["undone"]:
    2389:    if parts["assumed"]:
    2867:            parts = message.strip("\n").split("\n\n")

### Call 23

Command:
    grep -n "\[\"checks\"\]\|get(\"checks\")\|\"checks\":" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9847:        if cleared["step"] != "checks":
    plugins/factory/scripts/factory.py:11052:    for check in found.get("checks") or []:
    plugins/factory/scripts/landing.py:680:    checks = (pre.get("checks") or {}).get("checks") or []
    plugins/factory/scripts/landing.py:692:        "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
    plugins/factory/scripts/landing.py:867:            for k in c["checks"]
    plugins/factory/scripts/landing.py:1468:    if n := sum(not c["passed"] for c in parts["checks"]):
    plugins/factory/scripts/landing.py:1581:    checked = [c for c in batch if c["checks"]]
    plugins/factory/scripts/landing.py:1582:    if checked and all(k.get("passed") for c in checked for k in c["checks"]):
    plugins/factory/scripts/landing.py:1979:    part = pre.get("checks") or {}
    plugins/factory/scripts/landing.py:1982:    return [{"name": c["name"], "command": c["command"]} for c in part.get("checks") or []], None
    plugins/factory/scripts/landing.py:2025:    approved = mine.get("checks") or []
    plugins/factory/scripts/landing.py:2481:    checks = (pre.get("checks") or {}).get("checks")
    plugins/factory/scripts/train.py:513:            "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
    plugins/factory/scripts/train.py:1504:    "checks": (("agent", "{change}", "--task", "land-checks"),),
    plugins/factory/scripts/train.py:1656:        said, now = reading.get("checks") or {}, _clearance_now(main, reading)

### Call 24

Command:
    cat >> tests/test_acceptance.py <<'EOF'


    # ---------------------------------------------------------------- 511: the change's own base


    def _two_commits(repo: Path) -> str:
        """The change's branch, two commits past `main`, and `main`'s tip: their merge base."""
        fork = _git(repo, "rev-parse", "main")
        _git(repo, "checkout", "-q", "-b", NAME)
        for n in (1, 2):
            (repo / f"f{n}.txt").write_text(f"{n}\n", encoding="utf-8", newline="\n")
            _git(repo, "add", "-A")
            _git(repo, "commit", "-q", "-m", f"commit {n}")
        return fork


    SEES_BASE = "printf '%s' \"${SDLC_BASE-unset}\" > ../base.txt"


    def _seen(repo: Path) -> str | None:
        path = repo.parent / "base.txt"
        return path.read_text(encoding="utf-8") if path.is_file() else None


    def test_accept_sets_sdlc_base_to_the_merge_base(repo: Path, capsys, monkeypatch) -> None:
        """511 R1: every check is told `SDLC_BASE`, the merge base of the base branch and `HEAD`,
        over an inherited value; accept's JSON says it as `base`."""
        fork = _two_commits(repo)
        _write(repo, _checks(_check("Sees its base", SEES_BASE)))
        monkeypatch.setenv("SDLC_BASE", "bogus")
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0, out
        assert out["base"] == fork and _seen(repo) == fork, (out, _seen(repo))
        assert fork not in (_git(repo, "rev-parse", "HEAD~1"), "bogus")


    def test_accept_with_no_base_unsets_sdlc_base(repo: Path, capsys, monkeypatch) -> None:
        """511 R2: with no base branch to find, the variable is taken out, `base` is null, and the
        checks run and are judged as before."""
        _git(repo, "branch", "-m", "main", "trunk-less")
        _write(repo, _checks(_check("Sees its base", SEES_BASE), _check("Holds", "true")))
        monkeypatch.setenv("SDLC_BASE", "bogus")
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and out["passed"], out
        assert out["base"] is None and _seen(repo) == "unset", (out, _seen(repo))


    def test_accept_base_flag_names_an_ancestor_or_is_refused(repo: Path, capsys) -> None:
        """511 R3: `--base` gives the checks that commit, its full sha, only when it is an ancestor
        of `HEAD`; another commit, or a word that names none, is refused and nothing runs."""
        fork = _two_commits(repo)
        _write(repo, _checks(_check("Sees its base", SEES_BASE)))
        code = sdlc.cmd_accept(repo, "001", base=fork[:10])
        out = json.loads(capsys.readouterr().out)
        assert code == 0 and out["base"] == fork and _seen(repo) == fork, out
        (repo.parent / "base.txt").unlink()
        _git(repo, "checkout", "-q", "-b", "elsewhere", "main")
        (repo / "other.txt").write_text("other\n", encoding="utf-8", newline="\n")
        _git(repo, "add", "-A")
        _git(repo, "commit", "-q", "-m", "elsewhere")
        other = _git(repo, "rev-parse", "HEAD")
        _git(repo, "checkout", "-q", NAME)
        for value, why in ((other, "isn't an ancestor of HEAD"), ("no-such-commit", "names no commit")):
            code = sdlc.cmd_accept(repo, "001", base=value)
            out = json.loads(capsys.readouterr().out)
            assert code == 1 and out["passed"] is False and out["checks"] == [], out
            assert any(value in p and why in p for p in out["problems"]), out["problems"]
            assert _seen(repo) is None, "no check ran"
    EOF
    uv run --group dev pytest tests/test_acceptance.py -q -k "sdlc_base or base_flag" 2>&1 | tail -8
Exit: 0
Output:
    E       TypeError: cmd_accept() got an unexpected keyword argument 'base'

    tests/test_acceptance.py:353: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_acceptance.py::test_accept_sets_sdlc_base_to_the_merge_base
    FAILED tests/test_acceptance.py::test_accept_with_no_base_unsets_sdlc_base - ...
    FAILED tests/test_acceptance.py::test_accept_base_flag_names_an_ancestor_or_is_refused
    3 failed, 24 deselected in 0.93s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''def cmd_accept(root: Path, ident: str) -> int:
        """Run a change's acceptance checks from its checkout root, each through `sh -c`, and say
        which pass. A check passes when it exits 0 within CHECK_TIMEOUT and leaves the working tree as
        it found it: ship commits that tree. Never in ALLOW_RULES or a skill's allowed-tools, since an
        agent may have written the commands: a person sees them listed and answers a prompt first."""
        path = _one_change(root, ident)
        if path is None:
            return 1
        found = acceptance(path)
        checkout = checkout_of(path)
        results = []
    '''
    new = '''# The variable every acceptance check is told: the commit the change's own work sits on (511).
    BASE_ENV = "SDLC_BASE"


    def _accept_base(root: Path, checkout: Path, given: str | None) -> tuple[str | None, str | None]:
        """The commit `accept`'s checks compare against, as `SDLC_BASE`, and why `given` is refused:
        `given` (`--base`, which a landing train passes as the commit below the change's own) as its
        full sha, only when it names a commit that is an ancestor of `HEAD`; else the merge base of
        the base branch (`git.base`, as `load_config()` resolves it) and `HEAD`, or None when there
        is none to find."""
        if given is not None:
            sha = _git(checkout, "rev-parse", "--verify", "-q", f"{given}^{{commit}}")
            if not sha:
                return None, f"--base {given}: names no commit"
            if _git(checkout, "merge-base", "--is-ancestor", sha, "HEAD") is None:
                return None, f"--base {given}: isn't an ancestor of HEAD"
            return sha, None
        trunk = load_config(main_root(root))[0]["git"]["base"]
        return (_git(checkout, "merge-base", trunk, "HEAD") or None) if trunk else None, None


    def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
        """Run a change's acceptance checks from its checkout root, each through `sh -c`, and say
        which pass. A check passes when it exits 0 within CHECK_TIMEOUT and leaves the working tree as
        it found it: ship commits that tree. Each is told `SDLC_BASE` (`_accept_base()`, over any
        value inherited), or has it taken out when no base is found; a `base` that names no ancestor
        of `HEAD` is refused before any check runs. Never in ALLOW_RULES or a skill's allowed-tools,
        since an agent may have written the commands: a person sees them listed and answers a prompt
        first."""
        path = _one_change(root, ident)
        if path is None:
            return 1
        found = acceptance(path)
        checkout = checkout_of(path)
        sha, refused = _accept_base(root, checkout, base)
        if refused:
            report = {"change": path.name, "checks": [], "passed": False, "base": None}
            print(json.dumps({**report, "problems": [refused], "warnings": found["warnings"]},
                             indent=2, ensure_ascii=False))  # fmt: skip
            return 1
        env = {k: v for k, v in host_env().items() if k != BASE_ENV}
        if sha:
            env[BASE_ENV] = sha
        results = []
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''                stdin=subprocess.DEVNULL,
                    env=host_env(),
                    **_own_group(),
                )
                stdout, stderr = _communicate_whole(proc, CHECK_TIMEOUT)'''
    assert s.count(old2) == 1
    s = s.replace(old2, old2.replace("env=host_env(),", "env=env,"))
    old3 = '''    report = {"change": path.name, "checks": results, "passed": passed}
        print(json.dumps({**report, "problems": found["problems"]}, indent=2, ensure_ascii=False))
        return 0 if passed else 1


    @command(
        "accept",
        "run a change's acceptance checks from its checkout; never pre-approved",
        arg("id", help="the 3-digit id, e.g. 025"),
        arg("--shipping", action="store_true", help=SHIPPING_HELP),
    )
    def cli_accept(root: Path, home: Path, args) -> int:
        if args.shipping:
            _mark_shipping(root, args.id, "gate")
        return cmd_accept(root, args.id)'''
    new3 = '''    report = {"change": path.name, "checks": results, "passed": passed, "base": sha}
        print(json.dumps({**report, "problems": found["problems"], "warnings": found["warnings"]},
                         indent=2, ensure_ascii=False))  # fmt: skip
        return 0 if passed else 1


    @command(
        "accept",
        "run a change's acceptance checks from its checkout; never pre-approved",
        arg("id", help="the 3-digit id, e.g. 025"),
        arg("--shipping", action="store_true", help=SHIPPING_HELP),
        arg("--base", help="the commit the change's own work sits on, given to the checks as "
            "SDLC_BASE; an ancestor of HEAD, else refused (default: the merge base)"),
    )
    def cli_accept(root: Path, home: Path, args) -> int:
        if args.shipping:
            _mark_shipping(root, args.id, "gate")
        return cmd_accept(root, args.id, args.base)'''
    assert old3 in s
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    grep -n "def cmd_preflight\|def preflight_report\|_checks_report(" scripts/sdlc.py | head; grep -n "def test_" tests/test_preflight.py | head -5; sed -n 1,60p tests/test_preflight.py | grep -n "import\|def _\|sdlc =" 
Exit: 0
Output:
    3765:    found = _checks_report(path)
    3779:def _checks_report(path: Path) -> dict:
    11617:def cmd_preflight(root: Path, ident: str) -> int:
    11641:        "checks": _checks_report(path),
    147:def test_preflight_parts_equal_the_single_commands(change, capsys) -> None:
    170:def test_preflight_writes_nothing(change, capsys) -> None:
    179:def test_preflight_lists_untracked_paths_outside_the_change(change, capsys) -> None:
    195:def test_preflight_exits_1_on_a_part_s_problems_and_prints_every_part(change, capsys) -> None:
    204:def test_preflight_names_the_branches_that_apply(change, capsys) -> None:
    4:from __future__ import annotations
    6:import importlib.util
    7:import json
    8:import os
    9:import subprocess
    10:from pathlib import Path
    12:import pytest
    17:def _load():
    18:    spec = importlib.util.spec_from_file_location("sdlc_preflight", ROOT / "scripts" / "sdlc.py")
    19:    mod = importlib.util.module_from_spec(spec)
    24:sdlc = _load()

### Call 27

Command:
    cat >> tests/test_acceptance.py <<'EOF'


    MERGE_BASE_CHECK = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- README.md'


    def test_merge_base_checks_are_warned_never_refused(repo: Path, capsys, monkeypatch) -> None:
        """511 R6: a check naming `merge-base` as a word gets one warning, naming it and
        `"$SDLC_BASE"`, and is never a problem: `checks` exits 0, `accept` runs it and judges it by
        its exit, `vet --strict` says nothing, and `preflight`'s `checks` part carries the warning.
        A file with no such check has none."""
        _git(repo, "checkout", "-q", "-b", NAME)
        _write(repo, _checks(_check("Plain", "true"), _check("Unchanged", MERGE_BASE_CHECK),
                             _check("Hyphenated", "echo no-merge-base-here")))  # fmt: skip
        found = _read(repo)
        assert found["problems"] == [] and len(found["warnings"]) == 1, found
        warning = found["warnings"][0]
        assert warning.startswith("checks.md: ## Unchanged: "), warning
        assert "git merge-base" in warning and '"$SDLC_BASE"' in warning, warning
        assert "stack" in warning, warning
        code, out = _cmd(capsys, sdlc.cmd_checks, repo)
        assert code == 0 and out["warnings"] == [warning], out
        code, out = _cmd(capsys, sdlc.cmd_accept, repo)
        assert code == 0 and out["passed"] and out["warnings"] == [warning], out
        assert [c["name"] for c in out["checks"]] == ["Plain", "Unchanged", "Hyphenated"]
        assert [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"] == []
        sdlc.cmd_preflight(repo, "001")
        assert json.loads(capsys.readouterr().out)["checks"]["warnings"] == [warning]
        _write(repo, _checks(_check("Plain", "true")))
        assert _read(repo)["warnings"] == []
    EOF
    uv run --group dev pytest tests/test_acceptance.py -q -k "merge_base_checks" 2>&1 | tail -4
Exit: 0
Output:
    tests/test_acceptance.py:383: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_acceptance.py::test_merge_base_checks_are_warned_never_refused
    1 failed, 27 deselected in 0.29s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''CHECK_TIMEOUT = 300  # seconds for one check; a hung one fails rather than holds ship
    CHECK_OUTPUT_LINES = 40
    '''
    new = '''CHECK_TIMEOUT = 300  # seconds for one check; a hung one fails rather than holds ship
    CHECK_OUTPUT_LINES = 40
    # A check naming `merge-base` as a word compares against the merge base, which takes in the
    # change below once a landing train stacks this one (511): warned, never refused.
    MERGE_BASE_RE = re.compile(r"(?<![\\w-])merge-base(?![\\w-])")
    MERGE_BASE_WARNING = (
        "names git merge-base, which takes in the changes below it once a landing train stacks the "
        'change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change\\'s '
        "own work sits on"
    )
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    """A change's acceptance checks, in file order, and what's wrong with its checks.md. Never
        raises: an unreadable or malformed file is a problem, and a section with one is left out."""
        path = folder / CHECKS
        out: dict = {"path": CHECKS, "exists": path.is_file(), "checks": [], "problems": []}'''
    new = '''    """A change's acceptance checks, in file order, what's wrong with its checks.md, and the
        `warnings`, one for each check naming `merge-base` (`MERGE_BASE_RE`), which never refuse.
        Never raises: an unreadable or malformed file is a problem, and a section with one is left
        out."""
        path = folder / CHECKS
        out: dict = {"path": CHECKS, "exists": path.is_file(), "checks": [], "problems": [],
                     "warnings": []}  # fmt: skip'''
    assert old in s
    s = s.replace(old, new)
    old = '''        out["checks"].append({"name": name, "command": blocks[0]})
        return out
    '''
    new = '''        out["checks"].append({"name": name, "command": blocks[0]})
            if MERGE_BASE_RE.search(blocks[0]):
                out["warnings"].append(f"{CHECKS}: ## {name}: {MERGE_BASE_WARNING}")
        return out
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n 'MERGE_BASE_RE = ' scripts/sdlc.py; uv run --group dev pytest tests/test_acceptance.py -q 2>&1 | tail -8
Exit: 0
Output:
    1886:MERGE_BASE_RE = re.compile(r"(?<![\w-])merge-base(?![\w-])")
    E         {'base': '4f113163b5f8493af45cf7152d660b60229cbb49', 'warnings': []}
    E         Use -v to get more diff)

    tests/test_acceptance.py:261: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_acceptance.py::test_no_checks_file_is_no_checks - Assertion...
    FAILED tests/test_acceptance.py::test_accept_with_no_file_passes - AssertionE...
    2 failed, 26 passed in 5.61s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_acceptance.py")
    s = p.read_text()
    old = '''    assert _read(repo) == {"path": "checks.md", "exists": False, "checks": [], "problems": []}'''
    new = '''    assert _read(repo) == {"path": "checks.md", "exists": False, "checks": [], "problems": [],
                               "warnings": []}  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''    assert code == 0 and out == {"change": NAME, "checks": [], "passed": True, "problems": []}'''
    new = '''    head = _git(repo, "rev-parse", "HEAD")
        assert code == 0 and out == {"change": NAME, "checks": [], "passed": True, "base": head,
                                     "problems": [], "warnings": []}  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_acceptance.py -q 2>&1 | tail -2
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 5.40s

### Call 30

Command:
    uv run --group dev pytest tests/test_acceptance.py::test_accept_sets_sdlc_base_to_the_merge_base -q 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: ({'change': '001-reopen-drafts', 'checks': [{'name': 'Sees its base', 'command': 'printf \'%s\' "${SDLC_BASE-unset}" >...', 'exit': 0, 'passed': True, ...}], 'passed': True, 'base': 'ef393e20b93018df995ca2d872e0aaedf
    E       assert ('ef393e20b930...0aaedffcf07f6' == 'ef393e20b930...0aaedffcf07f6'
    E
    E           ef393e20b93018df995ca2d872e0aaedffcf07f6 and 'unset' == 'ef393e20b930...0aaedffcf07f6'
    E

### Call 31

Command:
    uv run --group dev pytest tests/test_acceptance.py::test_accept_with_no_base_unsets_sdlc_base -q 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
            assert code == 0 and out["passed"], out
    E       AssertionError: ({'change': '001-reopen-drafts', 'checks': [{'name': 'Sees its base', 'command': 'printf \'%s\' "${SDLC_BASE-unset}" >....}, {'name': 'Holds', 'command': 'true', 'exit': 0, 'passed': True, ...}], 'passed': True, 'bas
    E       assert (None is None and 'bogus' == 'unset'

### Call 32

Command:
    uv run --group dev pytest tests/test_acceptance.py::test_accept_base_flag_names_an_ancestor_or_is_refused -q 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    >           assert code == 1 and out["passed"] is False and out["checks"] == [], out
    E           AssertionError: {'change': '001-reopen-drafts', 'checks': [{'name': 'Sees its base', 'command': 'printf \'%s\' "${SDLC_BASE-unset}" > ../base.txt', 'exit': 0, 'passed': True, ...}], 'passed': True, 'base': '7d62d32269ee80d90873c
    E           assert (0 == 1)

### Call 33

Command:
    uv run --group dev pytest tests/test_acceptance.py::test_merge_base_checks_are_warned_never_refused -q 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'path': 'checks.md', 'exists': True, 'checks': [{'name': 'Plain', 'command': 'true'}, {'name': 'Unchanged', 'command'...se HEAD main)" HEAD -- README.md'}, {'name': 'Hyphenated', 'command': 'echo no-merge-base-here'
    E       assert ([] == []
    E

### Call 34

Command:
    uv run --group dev pytest tests/test_acceptance.py -q 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    ............................                                             [100%]
    28 passed in 5.55s
     scripts/sdlc.py          |  69 ++++++++++++++++++++++++++-----
     tests/test_acceptance.py | 104 ++++++++++++++++++++++++++++++++++++++++++++++-
     2 files changed, 161 insertions(+), 12 deletions(-)

### Call 35

Command:
    sed -n 1,80p tests/test_train.py | grep -n "import\|^factory\|^def \|needs_uv"; grep -n "^def _ready\|^def _repo\|^def _folder" -A25 tests/test_train.py | head -80
Exit: 0
Output:
    876-    (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
    877-    _git(root, "add", f"elsewhere-{n}.txt")
    878-    _git(root, "commit", "-q", "-m", f"main moves on, {n}")
    879-
    880-
    881-# ---------------------------------------------------------------- land stops at its commit (R2)
    882-
    883-
    884-@needs_uv
    885-def test_land_commits_and_leaves_the_rebase_to_the_train(tmp_path, capsys) -> None:
    886-    """R2: `land --by` ships and commits, then stops with `committed`: the branch's parent is
    887-    still its old base though the base branch moved, and a rerun says the same."""
    888-    root = _repo(tmp_path)
    889-    tree = _ready(root, "lone", {"lone.txt": "lone\n"})
    890-    base = _git(root, "rev-parse", "main")
    891-    _move(root, 1)
    892-    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    893-    assert (code, out["state"], out["round"]) == (0, "committed", None), out
    894-    assert "Sdlc-Landed: by=auto" in _git(tree, "log", "-1", "--format=%B")
    895-    assert _git(tree, "rev-parse", "HEAD^") == base, "not rebased: the train stacks it"

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    anchor = '''    record = _git(trees[1], "show", f"HEAD:.sdlc/work/{trees[1].name}/build/land-accept.md")
        assert record.startswith("ACCEPT: FAIL") and record.count("## Attempt") == 2, record
        assert len([s for s in _first_parent(root) if s.startswith("Close ")]) == 1
    '''
    assert s.count(anchor) == 1
    add = anchor + '''

    @pytest.mark.parametrize(
        ("entry", "given"),
        [
            (None, None),
            ({"on": None, "stacking": None}, None),
            ({"on": "f0f0f0f", "stacking": None}, "f0f0f0f"),
            ({"on": "a1a1a1a", "stacked": "b2b2b2b", "stacking": None}, "a1a1a1a"),
            ({"on": "f0f0f0f", "stacking": "a1a1a1a"}, None),
        ],
        ids=["no-train", "uncommitted", "committed", "stacked", "mid-stack"],
    )
    def test_accept_base_is_the_trains_on_only_while_settled(
        tmp_path, monkeypatch, entry, given
    ) -> None:
        """511 R4: `accept` and `precheck` pass `--base <on>` only for a change live in a train whose
        entry has `on` set and no `stacking`: the merge base `train` found once it is committed, the
        commit of the change below once stacked; else none, and `sdlc.py` takes the merge base."""
        folder = tmp_path / ".sdlc" / "work" / "002-bb"
        named = None if entry is None else ({"changes": {folder.name: entry}}, entry)
        monkeypatch.setattr(factory.train, "train_names", lambda root, f: named)
        assert factory.accept_base(tmp_path, folder) == given


    def _stacked_check(tmp_path: Path, command: str) -> tuple[Path, list[Path]]:
        """Two ready changes, aa and bb; bb's `checks.md` holds `command`."""
        root, trees = _three(tmp_path, check="true", n=2)
        (_folder(trees[1]) / "checks.md").write_text(
            f"# Checks\\n\\n> Acceptance checks.\\n\\n## Leaves aa.txt alone\\n\\n```sh\\n{command}\\n```\\n",
            encoding="utf-8",
        )
        return root, trees


    @needs_uv
    def test_a_check_on_sdlc_base_passes_as_stacked(tmp_path, capsys) -> None:
        """511 R5: change 2's check compares against `"$SDLC_BASE"`, which as stacked is the train's
        `on`, change 1's commit, so change 1's file is no difference of 2's: it passes before the
        stack and again as stacked, and both land."""
        root, trees = _stacked_check(tmp_path, 'git diff --quiet "$SDLC_BASE" HEAD -- aa.txt')
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys)
        last = readings[-1]
        assert last["next"] == "done" and not last["ejected"], last
        assert last["landed"] == [trees[0].name, trees[1].name], last
        steps = [(r["next"], r.get("change")) for r in readings]
        assert steps.count(("accept", trees[1].name)) == 1, "run again as stacked"
        record = _git(root, "show", f"main:.sdlc/work/{trees[1].name}/build/land-accept.md")
        assert record.startswith("ACCEPT: PASS") and record.count("## Attempt") == 2, record


    @needs_uv
    def test_a_check_on_merge_base_fails_as_stacked(tmp_path, capsys) -> None:
        """511 R5: the same check written with `git merge-base HEAD main` passes before the stack and
        fails as stacked, where the merge base lies below change 1: change 2 is ejected."""
        check = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt'
        root, trees = _stacked_check(tmp_path, check)
        _begin(root, capsys, "person")
        readings = drive_train(factory, root, capsys)
        last = readings[-1]
        assert last["next"] == "done" and last["landed"] == [trees[0].name], last
        assert [e["change"] for e in last["ejected"]] == [trees[1].name]
        assert "acceptance checks failed" in last["ejected"][0]["reason"], last["ejected"]
        commit = next(r for r in readings if r["next"] == "commit" and r["change"] == trees[1].name)
        assert commit["before"] == ["accept"], "passed before the train, on its own base"
    '''
    s = s.replace(anchor, add)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_train.py -q -k "accept_base_is or sdlc_base_passes or merge_base_fails" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E       AttributeError: module 'factory_train' has no attribute 'accept_base'
    E       AttributeError: module 'factory_train' has no attribute 'accept_base'
    E       AttributeError: module 'factory_train' has no attribute 'accept_base'
    E       AttributeError: module 'factory_train' has no attribute 'accept_base'
    E       AttributeError: module 'factory_train' has no attribute 'accept_base'
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert ('done' == 'done'
    E
    E           done and not [{'change': '002-bb', 'reason': 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand', 'cause': 'review'}])
    6 failed, 1 passed, 314 deselected in 9.32s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None, cpus: int | None = None
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
        `SDLC_CPUS`, and add the attempt on `build` to `build/land-accept.md`, vouched: what
        `cmd_accept()` and `cmd_precheck()` both run, each holding its weight in the machine's pool.
        `sdlc.py accept`'s JSON with the `verdict`, `attempt` and `to`; or why nothing was recorded."""
        path = accept_path(folder)
        code, found, said = _sdlc(["accept", folder.name], root, cpus=cpus)
    '''
    new = '''def accept_base(root: Path, folder: Path) -> str | None:
        """What `_accept_attempt()` passes `sdlc.py accept` as `--base`, for the checks' `SDLC_BASE`
        (511 R4): the train's `on` for change `folder` while it is live in one (`train.train_names()`)
        with `on` set and no `stacking` under way, the commit its own work sits on: the merge base the
        train found once it is committed, the commit of the change below once stacked. Else None, and
        `sdlc.py` takes the merge base."""
        named = train.train_names(root, folder)
        if named is None or named[1].get("stacking"):
            return None
        return named[1].get("on") or None


    def _accept_attempt(
        root: Path, folder: Path, build: str, by: str | None = None, cpus: int | None = None
    ) -> tuple[dict, str | None]:
        """Run change `folder`'s acceptance checks through `sdlc.py accept`, told `cpus` as their
        `SDLC_CPUS` and the train's base for them as `--base` (`accept_base()`), and add the attempt
        on `build` to `build/land-accept.md`, vouched: what `cmd_accept()` and `cmd_precheck()` both
        run, each holding its weight in the machine's pool. `sdlc.py accept`'s JSON with the
        `verdict`, `attempt` and `to`; or why nothing was recorded."""
        path = accept_path(folder)
        base = accept_base(root, folder)
        told = ["--base", base] if base else []
        code, found, said = _sdlc(["accept", folder.name, *told], root, cpus=cpus)
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_train.py -q -k "accept_base_is or sdlc_base_passes or merge_base_fails" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-3552/test_a_check_on_sdlc_base_pass0/host', 'show', 'main:.sdlc/work/002-bb/build/lan
    1 failed, 6 passed, 314 deselected in 8.84s

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    record = _git(root, "show", f"main:.sdlc/work/{trees[1].name}/build/land-accept.md")'''
    new = '''    # The `Close` commit's first parent is the change's own, which still holds its folder.
        record = _git(root, "show", f"main^:.sdlc/work/{trees[1].name}/build/land-accept.md")'''
    assert old in s
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest tests/test_train.py -q -k "accept_base_is or sdlc_base_passes or merge_base_fails" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Output:
    7 passed, 314 deselected in 8.98s

### Call 39

Command:
    uv run --group dev pytest tests/test_train.py -q -k "accept_base_is" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert 'f0f0f0f' == None
    E        +  where 'f0f0f0f' = <function accept_base at 0x1077d0e00>(PosixPath('<tmp>/pytest-of-<user>/pytest-3558/test_accept_base_is_the_trains4'), PosixPath('/private/var/folders/9f/0h
    E        +    where <function accept_base at 0x1077d0e00> = factory.accept_base
    1 failed, 4 passed, 316 deselected in 0.36s

### Call 40

Command:
    uv run --group dev pytest tests/test_train.py -q -k "sdlc_base_passes" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'done', 'change': None, 'worktree': None, ...}
    E       assert ('done' == 'done'
    E
    E           done and not [{'change': '002-bb', 'reason': 'its acceptance checks failed on the change as rebased, in build/land-accept.md: ship it by hand', 'cause': 'review'}])
    1 failed, 320 deselected in 4.25s

### Call 41

Command:
    uv run --group dev pytest tests/test_train.py -q -k "accept_base_is or sdlc_base_passes or merge_base_fails or acceptance" 2>&1 | tail -2; uv run --group dev pytest tests/test_modules.py -q 2>&1 | tail -2
Exit: 0
Output:
    FAILED tests/test_train.py::test_a_check_on_sdlc_base_passes_as_stacked - Ass...
    1 failed, 7 passed, 313 deselected in 11.99s
    FAILED tests/test_modules.py::test_every_core_host_command_gets_host_env - As...
    1 failed, 180 passed in 30.39s

### Call 42

Command:
    uv run --group dev pytest tests/test_train.py -q -k "accept_base_is or sdlc_base_passes or merge_base_fails or acceptance" 2>&1 | tail -2; uv run --group dev pytest tests/test_modules.py -q -k host_env 2>&1 | grep -E "^E  " | head -20
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 313 deselected in 12.63s
    E       AssertionError: these start a host command without host_env(): ['sdlc.py:3905 in cmd_accept']
    E       assert not ['sdlc.py:3905 in cmd_accept']

### Call 43

Command:
    grep -n "def test_every_core_host_command_gets_host_env" -B5 -A40 tests/test_modules.py | head -70
Exit: 0
Output:
    1455-    assert reruns == CORE_RERUNS, reruns
    1456-
    1457-
    1458-# 333 R3: every git child either script starts, counted when the change was built; fewer found
    1459-# means the check lost sight of some.
    1460-GIT_CHILDREN_FLOOR = 31
    1461-# The one git call left with the environment it inherits: a tracker never imports `sdlc.py`, and
    1462-# `remote -v` reads config alone, firing no hook (333's spec, Design).
    1463-GIT_EXEMPT = {("github.py", "remote")}
    1464-GIT_ENV_OWNERS = {"sdlc", "factory"}
    1465-
    1466-
    1467-def _git_argv(node: ast.AST) -> bool:
    1468-    """Whether `node` is a list literal starting `"git"`."""
    1469-    return (
    1470-        isinstance(node, ast.List)
    1471-        and bool(node.elts)
    1472-        and isinstance(node.elts[0], ast.Constant)
    1473-        and node.elts[0].value == "git"
    1474-    )

### Call 44

Command:
    grep -n "def _given_host_env" -A20 tests/test_modules.py
Exit: 0
Output:
    1392-    """Whether `call` passes as `env=` a `host_env()` call, bare or as `sdlc.host_env()`, or as
    1393-    the first entry a dict unpacks, its own values over it."""
    1394-    for keyword in call.keywords:
    1395-        value = keyword.value
    1396-        if isinstance(value, ast.Dict) and value.keys and value.keys[0] is None:
    1397-            value = value.values[0]
    1398-        if keyword.arg == "env" and isinstance(value, ast.Call):
    1399-            func = value.func
    1400-            if isinstance(func, ast.Name) and func.id == "host_env":
    1401-                return True
    1402-            if isinstance(func, ast.Attribute) and func.attr == "host_env":
    1403-                return isinstance(func.value, ast.Name) and func.value.id == "sdlc"
    1404-    return False
    1405-
    1406-
    1407-def _shell_child(call: ast.Call) -> bool:
    1408-    """Whether `call`'s argv is `_sh(...)` or `sdlc._sh(...)`: a host's command."""
    1409-    first = call.args[0] if call.args else None
    1410-    if not isinstance(first, ast.Call):
    1411-        return False

### Call 45

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''    env = {k: v for k, v in host_env().items() if k != BASE_ENV}
        if sha:
            env[BASE_ENV] = sha
    '''
    new = '''    # The script's value over any inherited one, or none at all (R2).
        env = {k: v for k, v in os.environ.items() if k != BASE_ENV}
        if sha:
            env[BASE_ENV] = sha
    '''
    assert old in s; s = s.replace(old, new)
    old = "                env=env,\n                **_own_group(),"
    assert s.count(old) == 1
    s = s.replace(old, "                env=host_env(env),\n                **_own_group(),")
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_modules.py -q -k host_env 2>&1 | tail -1; uv run --group dev pytest tests/test_acceptance.py -q 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 180 deselected in 0.42s
    28 passed in 5.52s

### Call 46

Command:
    sed -n 800,840p tests/test_land.py; sed -n 3000,3022p tests/test_land.py
Exit: 0
Output:
        first = step3.split("factory.py accept <NNN>", 1)[0]
        assert "for a change with `checks` not `passed`" in first, first[-400:]


    @needs_uv
    def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
        """308 R11: a change whose checks passed on the build as it stands has each check `passed`,
        shown so under them; with every checked change passed the question says they passed and run
        again as stacked, and `land` needs no `accept` first."""
        root = _repo(tmp_path)
        tree, folder = _at_build(root, "passed")
        assert _run(capsys, factory.landing.cmd_precheck, tree, "001")[0] == 0
        _staged(folder, "test")
        pre, _ = factory.landing._preflight(folder, tree)
        parts = factory.landing.land_parts(folder, pre, tree)
        assert parts["checks"] == [{"name": "It runs", "command": "true", "passed": True}]
        shown = factory.landing.land_shown([{"change": folder.name, **parts}])
        assert "  - It runs: true (passed on the build as it stands)" in shown, shown
        asked = factory.landing.land_question([{"change": folder.name, **parts}], "main")
        assert "its acceptance checks passed as shown, and run again as stacked" in asked

### Call 47

Command:
    sed -n 836,850p plugins/factory/scripts/landing.py; grep -n "def land_shown\|def land_details\|\"details\"\|\"signals\"" plugins/factory/scripts/landing.py | head; grep -n "^CHECKS = \|^def _ready\|^def _repo" tests/test_land.py
Exit: 0
Output:
    def land_shown(batch: list[dict]) -> str:
        """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so), its person's steps, its cases and their cap,
        the host's probe's signal (`Host's probe:`, 365 R9), its deploy and the base's cleanup (448
        R12, 452 R8), each close key its own config sets (`What a close runs, as it sets it:`, 452
        R6), each undone note with its disposition,
        each assumed decision with what the build assumed and the approver's reason
        (`_assumed_shown()`), each default the approver settled with its reason, its `How to
        recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes
        `Shown at landing:`, the agents' unread findings `Findings to read:` (479 R6) and the `Looks
    839:def land_shown(batch: list[dict]) -> str:
    1665:    eye = [f"{c['change']}: {'; '.join(c['signals'])}." for c in batch if c["signals"]]
    1730:            "impact": read_impact(folder), "signals": signals, "signal_kinds": kinds,
    1757:    clear = bool(batch) and not any(c["signals"] for c in batch)
    1763:    asked = {"question": None, "details": None, "typed": None}
    435:def _repo(tmp_path: Path) -> Path:
    446:def _ready(
    726:CHECKS = "# Checks\n\n> Acceptance checks.\n\n## It runs\n\n```sh\ntrue\n```\n"

### Call 48

Command:
    sed -n 1755,1800p plugins/factory/scripts/landing.py; grep -n "\"details\"\]\|\[\"shown\"\]" tests/test_land.py | head -5
Exit: 0
Output:
        return path.read_text(encoding="utf-8") if path.is_file() else f"# {folder.name} — entries\n"


    def retired_ids(folder: Path) -> list[str]:
        """The nits the change's `entries.md` retires: each `Retire <id>:` line before its first
        entry."""
        found = []
        for line in held_text(folder).splitlines():
            if line.startswith("## "):
                break
            if m := RETIRE_RE.match(line.strip()):
                found.append(m.group(1))
        return found


    851:        assert said in batch["shown"], batch["shown"]
    854:    assert "(at most $10)" in batch["details"], "two changes with cases, $5 each"
    882:    shown = batch["shown"]
    949:    assert "its assumed decisions confirmed as shown" in batch["details"], batch["details"]
    968:    shown = batch["shown"]

### Call 49

Command:
    grep -n "def land_question" -A30 plugins/factory/scripts/landing.py | grep -n "shown\|checks" ; grep -n "def ask_fields" -A15 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    10:1548-    with its approver's impact or the one the person gives; a clause for the checks
    11:1549-    (passed as shown, and run again as stacked, when every change with checks has them `passed`,
    12:1550-    308 R11; else run as shown, and again as stacked), the person's steps (run or confirmed by
    15:1553-    shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
    2378:def ask_fields(long: str, opening: str, eye: list[str], hold: dict | None = None) -> dict:
    2379-    """`question`, `details` and `typed` from a long builder's `long` question and the short
    2380-    form's `opening` and `eye` lines (499 R1): `details` is `long` up to its closing
    2381-    ` (<answers>)`, byte for byte. Its answers, then the long question's overflow on a `hold`'s
    2382-    `typed`, are cut by `dialog_answers()`; the hold's own `answer` and `plain`, where its
    2383-    `typed` holds them, stay typed, as the long question leaves them."""
    2384-    details, _, answers = long.rpartition(" (")
    2385-    shown = answers.removesuffix(")").split(" / ")
    2386-    held = (hold or {}).get("typed") or []
    2387-    own = [t for t in held if t in ((hold or {}).get("answer"), (hold or {}).get("plain"))]
    2388-    pool = [*shown, *(t for t in held if t not in own)]
    2389-    dialog, typed = dialog_answers(pool, own)
    2390-    return {"details": details, "question": short_question(opening, eye, dialog, typed),
    2391-            "typed": typed}  # fmt: skip
    2392-
    2393-

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    s = p.read_text()
    anchor = '''@needs_uv
    def test_land_check_shows_each_changes_checks_cases_notes_decisions_and_recovery('''
    assert s.count(anchor) == 1
    add = '''@needs_uv
    def test_a_merge_base_check_is_warned_at_the_landing(tmp_path, capsys) -> None:
        """511 R7: a change whose check names `merge-base` has that check's `warning` from
        `sdlc.py`, shown after its command under Acceptance checks and added to its `checks`
        signal, never an exclusion; a change whose checks name none has neither."""
        root = _repo(tmp_path)
        warned = _ready(root, "warned", "warned's one")
        plain = _ready(root, "plain", "plain's one")
        command = 'git diff --quiet "$(git merge-base HEAD main)" HEAD -- a.txt'
        (_folder(warned) / "checks.md").write_text(
            f"# Checks\\n\\n> Acceptance checks.\\n\\n## Unchanged\\n\\n```sh\\n{command}\\n```\\n",
            encoding="utf-8",
        )
        (_folder(plain) / "checks.md").write_text(CHECKS, encoding="utf-8")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        by = {c["change"]: c for c in batch["batch"]}
        assert set(by) == {warned.name, plain.name}, batch["excluded"]
        [check] = by[warned.name]["checks"]
        warning = check["warning"]
        assert warning.startswith("checks.md: ## Unchanged: ") and '"$SDLC_BASE"' in warning, check
        assert f"  - Unchanged: {command}\\n    warning: {warning}" in batch["shown"], batch["shown"]
        kinds = dict(zip(by[warned.name]["signals"], by[warned.name]["signal_kinds"], strict=True))
        assert kinds[warning] == "checks", kinds
        assert by[plain.name]["checks"] == [
            {"name": "It runs", "command": "true", "passed": False, "warning": None}
        ]
        assert by[plain.name]["signals"] == ["acceptance checks to run: 1"], by[plain.name]
        assert "  - It runs: true\\n" in batch["shown"] + "\\n", batch["shown"]
        assert batch["shown"].count("warning: ") == 1, batch["shown"]


    ''' + anchor
    s = s.replace(anchor, add)
    s = s.replace('''    assert by[full.name]["checks"] == [{"name": "It runs", "command": "true", "passed": False}]''',
     '''    assert by[full.name]["checks"] == [
            {"name": "It runs", "command": "true", "passed": False, "warning": None}
        ]''')
    s = s.replace('''    assert parts["checks"] == [{"name": "It runs", "command": "true", "passed": True}]''',
     '''    assert parts["checks"] == [
            {"name": "It runs", "command": "true", "passed": True, "warning": None}
        ]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_land.py -q -k "merge_base_check_is_warned" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Output:
    E       KeyError: 'warning'
    1 failed, 295 deselected in 1.91s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    return {
            "checks": [{"name": c["name"], "command": c["command"], "passed": passed}
                       for c in checks],'''
    new = '''    warned = check_warnings(checks, (pre.get("checks") or {}).get("warnings") or [])
        return {
            "checks": [{"name": c["name"], "command": c["command"], "passed": passed,
                        "warning": warned.get(c["name"])} for c in checks],'''
    assert old in s; s = s.replace(old, new)
    old = '''def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:'''
    new = '''def check_warnings(checks: list[dict], warnings: list[str]) -> dict[str, str]:
        """Each of `sdlc.py`'s `warnings` for a change's `checks` (511 R6, R7), by the check it names:
        a warning starts `checks.md: ## <name>: `, matched to the longest name that fits, so a name
        holding `: ` takes only its own."""
        names = sorted((c["name"] for c in checks), key=len, reverse=True)
        out: dict[str, str] = {}
        for warning in warnings:
            name = next((n for n in names if warning.startswith(f"checks.md: ## {n}: ")), None)
            if name is not None:
                out.setdefault(name, warning)
        return out


    ''' + old
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''            f"{k['name']}: {k['command']}"
                + (" (passed on the build as it stands)" if k.get("passed") else "")
                for k in c["checks"]'''
    new = '''            f"{k['name']}: {k['command']}"
                + (" (passed on the build as it stands)" if k.get("passed") else "")
                + (f"\\n  warning: {k['warning']}" if k.get("warning") else "")
                for k in c["checks"]'''
    assert old in s; s = s.replace(old, new)
    old = '''    if n := sum(not c["passed"] for c in parts["checks"]):
            add("checks", f"acceptance checks to run: {n}")
    '''
    new = old + '''    # A check comparing against `git merge-base` can fail as stacked (511 R7): a line of the same
        # kind, never an exclusion.
        add("checks", *(c["warning"] for c in parts["checks"] if c.get("warning")))
    '''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_land.py -q -k "merge_base_check_is_warned" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    1 passed, 295 deselected in 1.14s

### Call 52

Command:
    uv run --group dev pytest tests/test_land.py -q -k "merge_base_check_is_warned" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       KeyError: 'checks.md: ## Unchanged: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change\'s own work sits on
    1 failed, 295 deselected in 1.27s

### Call 53

Command:
    uv run --group dev pytest tests/test_land.py -q -k "merge_base_check_is_warned" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'acceptance checks to run: 1': 'checks'}
    E       assert None == 'checks'
    E        +  where None = <built-in method get of dict object at 0x10cc4fa40>('checks.md: ## Unchanged: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare agai

### Call 54

Command:
    uv run --group dev pytest tests/test_land.py -q -n 6 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 97%]
    ........                                                                 [100%]
    296 passed in 46.77s

### Call 55

Command:
    echo "SDLC_CPUS=$SDLC_CPUS" && python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), its person's steps'''
    new = '''    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), and its `warning`, the
        line `sdlc.py` wrote of it, else None (`check_warnings()`, 511 R7), its person's steps'''
    assert old in s; s = s.replace(old, new)
    old = '''    a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
        checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3),'''
    new = '''    a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
        checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3) or
        one carries a `warning` (511 R7),'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    SDLC_CPUS=1

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''    has: its checks (each passed one saying so), its person's steps, its cases and their cap,'''
    new = '''    has: its checks (each passed one saying so, and a check's `warning` on the line after its
        command, 511 R7), its person's steps, its cases and their cap,'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n '"approve": ' plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    7953:    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
    7960:    "spec": "spec", "approve": "build", "rework": "rework", "fix": "gate-fix", "mend": "mend",
    7977:             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip

### Call 57

Command:
    sed -n 7995,8045p plugins/factory/scripts/factory.py
Exit: 0
Output:
                              "deleted": "path side commit base kept stage moved"},
            "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
                            "replayed": "", "clean": ""},
            "land-arbitrate": {"main": "round diff"},
            "land-checks": {"main": "approved current changed removed"},
            "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
                      "direction": "id words", "fix": "round rel"},
            "patch-review": {"main": "round base paths"},
            "autopilot": {"wave": "brief", "intent": "brief seed template"},
        }.items()
    }  # fmt: skip
    # The prompts a session reads itself, never sent to an agent and never parsed into parts: the
    # supervisor's own (485), which the build and land skills name and `instruct --hook` points back to
    # after a context summary. A file of `PROMPTS_DIR` is one of these or a key of `PROMPT_PARTS`.
    SESSION_PROMPTS = ("orienting",)
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),

### Call 58

Command:
    sed -n 200,240p tests/test_prompts.py; sed -n 140,200p tests/test_prompts.py | grep -n "def task" -A15
Exit: 0
Output:
        return _approve_defaults(c, bare=False)


    def _decided(c: Case, source: str) -> str:
    3:    def task(self, state: dict, task: str, role: str, decided: str | None = None, **kw) -> str:
    4-        planned = factory._task(self.root, self.folder, state, task, role, decided, **kw)
    5-        assert not isinstance(planned, str), planned
    6-        return planned[0]
    7-
    8-    def land(self, task: str, role: str) -> str:
    9-        self.write("reviews/land-1/.keep", "")
    10-        planned = factory._land_task(self.root, self.folder, task, role)
    11-        assert not isinstance(planned, str), planned
    12-        return planned[0]
    13-
    14-
    15-def _state(**over) -> dict:
    16-    state = {
    17-        "next": "build", "round": 1, "missing": [], "rounds": [], "reworked": None,
    18-        "settled": [], "untouched": [], "repeats": [], "handed": [], "exhausted": False,

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = '''def _approve_defaults(c: Case, bare: bool, **over) -> str:'''
    new = '''MERGE_BASE_WARNING = (
        "checks.md: ## Unchanged: names git merge-base, which takes in the changes below it once a "
        'landing train stacks the change, so it can fail as stacked: compare against "$SDLC_BASE", '
        "the commit the change's own work sits on"
    )


    def _approve_checks_base(c: Case, code: int = 0, warnings: tuple[str, ...] = (MERGE_BASE_WARNING,),
                             written: bool = True) -> str:  # fmt: skip
        """511 R8: a change whose acceptance checks carry warnings, as `sdlc.py checks` reads them."""
        if written:
            c.write("checks.md", "# Checks\\n\\n> x.\\n\\n## Unchanged\\n\\n```sh\\ngit merge-base\\n```\\n")
        asked = []

        def sdlc(args, cwd, **kw):
            asked.append(args)
            return code, {"warnings": list(warnings)} if code == 0 else None, ""

        c.mp.setattr(factory, "_sdlc", sdlc)
        told = _approve(c)
        assert asked == ([["checks", NAME]] if written else []), asked
        return told


    ''' + old
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    "approve-irreversible": _approve_irreversible,'''
    new = old + '''\n    "approve-checks-base": _approve_checks_base,'''
    assert s.count(old) == 1; s = s.replace(old, new)
    s += '''

    def test_the_approver_is_told_of_merge_base_checks_only_when_warned(tmp_path, monkeypatch) -> None:
        """511 R8: the approve prompt names each warned check and `"$SDLC_BASE"`; a change with no
        `checks.md`, no warning, or a `checks` call that fails gets no part, and is never refused."""
        told = _approve_checks_base(Case(tmp_path / "warned", monkeypatch))
        assert MERGE_BASE_WARNING in told and '"$SDLC_BASE"' in told, told
        plain = _approve(Case(tmp_path / "plain", monkeypatch))
        assert told.startswith(plain.rstrip()[: len(plain) // 2])
        for name, over in (("none", {"written": False}), ("unwarned", {"warnings": ()}),
                           ("failed", {"code": 1})):  # fmt: skip
            quiet = _approve_checks_base(Case(tmp_path / name, monkeypatch), **over)
            assert quiet == plain, name
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest tests/test_prompts.py -q -k "checks_base or merge_base" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: []
    E       assert [] == [['checks', '...open-drafts']]
    E
    E         Right contains one more item: ['checks', '008-reopen-drafts']
    E         Use -v to get more diff
    1 failed, 105 deselected in 1.88s

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''                    "undone": "", "irreversible": "base touched", "autopilot": "policy",
                        "directed": "directions"},'''
    new = '''                    "undone": "", "irreversible": "base touched", "autopilot": "policy",
                        "directed": "directions", "checks-base": "checks"},'''
    assert old in s; s = s.replace(old, new)
    old = '''        if touched:
                prompt += " " + prompt_part(
                    "approve", "irreversible", base=base, touched=", ".join(touched)
                )
            return prompt, folder / "decision.md", False'''
    new = '''        if touched:
                prompt += " " + prompt_part(
                    "approve", "irreversible", base=base, touched=", ".join(touched)
                )
            if warned := check_warnings(root, folder):
                prompt += " " + prompt_part("approve", "checks-base", checks="; ".join(warned))
            return prompt, folder / "decision.md", False'''
    assert old in s; s = s.replace(old, new)
    old = '''def accept_base(root: Path, folder: Path) -> str | None:'''
    new = '''def check_warnings(root: Path, folder: Path) -> list[str]:
        """The warnings `sdlc.py checks` of this factory's own version gives change `folder`'s
        acceptance checks (511 R8), one for each check naming `merge-base`: never parsed here. None
        with no `checks.md`, or when the call fails, which is never a refusal."""
        if not (folder / "checks.md").is_file():
            return []
        code, found, _ = _sdlc(["checks", folder.name], root)
        if code or found is None:
            return []
        return [str(w) for w in found.get("warnings") or []]


    ''' + old
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    p = Path("plugins/factory/prompts/approve.md")
    s = p.read_text()
    s = s.rstrip("\n") + '''

    ## checks-base

    These acceptance checks name `git merge-base`, which takes in the change below once a landing train stacks this change, so they can fail as stacked though the change is right: ${checks}. A check comparing with where the change began compares against `"$$SDLC_BASE"`, which `sdlc.py accept` sets to the commit the change's own work sits on: for each, say whether it should be rewritten before it lands.
    '''
    p.write_text(s)
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("<path-to-clone>/.claude/worktrees/511-checks-know-their-base/tests/test_prompts.py")
    s = p.read_text()
    old = '''    plain = _approve(Case(tmp_path / "plain", monkeypatch))
        assert told.startswith(plain.rstrip()[: len(plain) // 2])
    '''
    new = '''    plain = _approve(Case(tmp_path / "plain", monkeypatch))
        assert MERGE_BASE_WARNING not in plain and "SDLC_BASE" not in plain, plain
    '''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    cd <path-to-clone>/.claude/worktrees/511-checks-know-their-base && SDLC_RECORD_PROMPTS=1 uv run --group dev pytest tests/test_prompts.py -q -k "approve-checks-base" 2>&1 | tail -2; cat tests/prompts/approve-checks-base.txt; echo; diff tests/prompts/approve.txt tests/prompts/approve-checks-base.txt
Exit: 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-checks-base]
    1 failed, 105 deselected in 0.30s
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an
    1c1
    < Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; a
    \ No newline at end of file
    ---
    > Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; a
    \ No newline at end of file

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/approve.md")
    s = p.read_text()
    old = s[s.index("## checks-base"):]
    new = '''## checks-base

    These acceptance checks can fail once a landing train stacks this change, though the change is right: ${checks}. For each, say whether it should be rewritten to compare against `"$$SDLC_BASE"` before it lands.
    '''
    p.write_text(s.replace(old, new))
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest tests/test_prompts.py -q -k "approve-checks-base" 2>&1 | tail -1; tail -c 520 tests/prompts/approve-checks-base.txt; echo; uv run --group dev pytest tests/test_prompts.py -q 2>&1 | tail -2
Exit: 0
Output:
    1 failed, 105 deselected in 0.13s
     `M` and its value `med` or `low`, weighed as a reviewer weighs a nit; anything bigger stays a seed. These acceptance checks can fail once a landing train stacks this change, though the change is right: checks.md: ## Unchanged: names git me
    FAILED tests/test_prompts.py::test_the_approver_is_told_of_merge_base_checks_only_when_warned
    1 failed, 105 passed in 2.28s

### Call 62

Command:
    uv run --group dev pytest tests/test_prompts.py -q -k "only_when_warned" 2>&1 | grep -E "^E  " | head -8
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 63

Command:
    uv run --group dev pytest tests/test_prompts.py -q -k "only_when_warned" 2>&1 | grep -E "^E  " | head -8
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = s[s.index("def test_the_approver_is_told_of_merge_base_checks_only_when_warned"):]
    new = '''def test_the_approver_is_told_of_merge_base_checks_only_when_warned(tmp_path, monkeypatch) -> None:
        """511 R8: the approve prompt names each warned check and `"$SDLC_BASE"`; a change with no
        `checks.md`, no warning, or a `checks` call that fails gets no part, and is never refused."""

        def told(name: str, render, **over) -> str:
            case = Case(tmp_path / name, monkeypatch)
            return render(case, **over).replace(str(case.root), "<root>")

        warned = told("warned", _approve_checks_base)
        assert MERGE_BASE_WARNING in warned and '"$SDLC_BASE"' in warned, warned
        plain = told("plain", _approve)
        assert "SDLC_BASE" not in plain, plain
        for name, over in (("none", {"written": False}), ("unwarned", {"warnings": ()}),
                           ("failed", {"code": 1})):  # fmt: skip
            assert told(name, _approve_checks_base, **over) == plain, name
    '''
    p.write_text(s.replace(old, new))
    EOF
    grep -n "def _marked" -A8 tests/test_prompts.py
Exit: 0
Output:
    612:def _marked(text: str, root: Path) -> str:
    613-    """`text` with what varies by run marked: the script's own path, then the temp root."""
    614-    script = factory.FACTORY_SCRIPT.as_posix()
    615-    text = text.replace(shlex.quote(script), "<factory-script>").replace(script, "<factory-script>")
    616-    return text.replace(str(root), "<root>").replace(root.as_posix(), "<root>")
    617-
    618-
    619-def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    620-    case = Case(tmp_path / name, monkeypatch)

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py")
    s = p.read_text()
    old = '''        return render(case, **over).replace(str(case.root), "<root>")'''
    new = '''        return _marked(render(case, **over), case.root)'''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest tests/test_prompts.py -q -k "only_when_warned or approve" 2>&1 | tail -2
Exit: 0
Output:
    .................                                                        [100%]
    17 passed, 89 deselected in 0.15s

### Call 66

Command:
    uv run --group dev pytest tests/test_prompts.py -q -k "only_when_warned" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or
    E       assert ('checks.md: ## Unchanged: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare against "$SDLC_BASE", the commit the change\'s own work sits on'
    1 failed, 105 deselected in 33.71s

### Call 67

Command:
    uv run --group dev pytest tests/test_prompts.py -q 2>&1 | tail -1
Exit: 0
Output:
    106 passed in 1.25s

### Call 68

Command:
    grep -n "def read_only_command" -A45 plugins/factory/scripts/landing.py | head -70
Exit: 0
Output:
    1952-        if program not in READ_ONLY_PROGRAMS:
    1953-            return f"`{program}` isn't a read-only program the list names"
    1954-        if program == "git" and (len(words) < 2 or words[1] not in READ_ONLY_GIT):
    1955-            said = " ".join(words[:2])
    1956-            return f"`{said}`: git runs unattended only as git log, git show or git diff"
    1957-        follows = GREP_FOLLOWS - (UGREP_EXTENSION if program == "ugrep" else frozenset())
    1958-        for word in words[1:]:
    1959-            if program == "git" and word.startswith(READ_ONLY_GIT_REFUSED):
    1960-                return f"`{word}` makes git write a file or run a program"
    1961-            short = word.startswith("-") and not word.startswith("--")
    1962-            name = word.partition("=")[0] if word.startswith("--") else ""
    1963-            prefix = len(name) - 2 >= GREP_FOLLOWS_MIN
    1964-            if program in GREPS and (
    1965-                (prefix and any(long.startswith(name) for long in GREP_FOLLOWS_LONG))
    1966-                or (short and follows & set(word[1:]))
    1967-                or (word.startswith("-") and GREP_FOLLOWS_ACTION in word)
    1968-                or word == GREP_FOLLOWS_ACTION
    1969-            ):
    1970-                return f"`{word}` makes grep follow symlinks, which can lead out of the checkout"
    1971-            if program in GREPS and (name in GREP_REFUSED_LONG or word.startswith("---")):

### Call 69

Command:
    grep -n 'SDLC_BASE' plugins/factory/agents/builder.md docs/REFERENCE.md skills/ship/SKILL.md; sed -n 150,158p skills/ship/SKILL.md
Exit: 0
Output:
    plugins/factory/agents/builder.md:134:changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    plugins/factory/agents/builder.md:138:`git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    plugins/factory/agents/builder.md:139:`SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    plugins/factory/agents/builder.md:140:`$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.
    docs/REFERENCE.md:1370:runs each from the change's checkout root. Every check `accept` runs is told `SDLC_BASE`, the
    docs/REFERENCE.md:1374:variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    skills/ship/SKILL.md:155:stacks it, rather than `"$SDLC_BASE"`, and runs as before. Only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
    nothing.

    With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
    command, as listed, and under the one it names each line of the `checks` part's `warnings`: that
    check compares against `git merge-base`, which takes in the change below once a landing train
    stacks it, rather than `"$SDLC_BASE"`, and runs as before. Only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on
    purpose: an agent may have written those commands, so the person sees them above and answers the
    prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its
    command exits non-zero, times out, or leaves the working tree changed (`left`). **A failure stops

### Call 70

Command:
    uv run --quiet --script scripts/sdlc.py checks 511
Exit: 0
Output:
      "checks": [
        {
          "name": "The builder names SDLC_BASE",
          "command": "grep -qF 'names `\"$SDLC_BASE\"`, quoted, and never `git merge-base`' plugins/factory/agents/builder.md && grep -qF '`git diff --quiet \"$SDLC_BASE\" -- <file>`' plugins/factory/agents/builder.md && grep -qF '`SDLC_BASE=$(
        },
        {
          "name": "The reference states SDLC_BASE",
          "command": "grep -qF 'Every check `accept` runs is told `SDLC_BASE`' docs/REFERENCE.md && grep -qF '`accept --base <commit>`' docs/REFERENCE.md && grep -qF 'variable is unset' docs/REFERENCE.md && grep -qF 'whose command names `merge-
        },
        {
          "name": "Ship shows the warnings",
          "command": "grep -qF \"each line of the \\`checks\\` part's \\`warnings\\`\" skills/ship/SKILL.md"
        }
      ],
      "problems": [],
      "warnings": [
        "checks.md: ## The builder names SDLC_BASE: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare against \"$SDLC_BASE\", the commit the change's own work si
        "checks.md: ## The reference states SDLC_BASE: names git merge-base, which takes in the changes below it once a landing train stacks the change, so it can fail as stacked: compare against \"$SDLC_BASE\", the commit the change's own work
      ]
    }

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/511-checks-know-their-base/checks.md")
    s = p.read_text()
    s = s.replace("""grep -qF 'names `"$SDLC_BASE"`, quoted, and never `git merge-base`' plugins/factory/agents/builder.md && grep -qF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md && grep -qF '`SDLC_BASE=$(git merge-base HEAD <base>) sh -c' plugins/factory/agents/builder.md""",
    """grep -qF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md && grep -qF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md && grep -qF 'HEAD <base>) sh -c' plugins/factory/agents/builder.md""")
    s = s.replace("""grep -qF 'whose command names `merge-base` is warned about' docs/REFERENCE.md""",
    """grep -qF 'is warned about (the `warnings` of `checks`, `accept`' docs/REFERENCE.md""")
    s = s.replace('''grep -qF "each line of the \\`checks\\` part's \\`warnings\\`" skills/ship/SKILL.md''',
    """grep -qF 'and under the one it names each line of the `checks` part' skills/ship/SKILL.md""")
    p.write_text(s)
    EOF
    grep -n "grep" .sdlc/work/511-checks-know-their-base/checks.md
Exit: 0
Output:
    16:grep -qF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md && grep -qF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md && grep -qF 'HEAD <base>) sh -c' plugins/factory/ag
    25:grep -qF 'Every check `accept` runs is told `SDLC_BASE`' docs/REFERENCE.md && grep -qF '`accept --base <commit>`' docs/REFERENCE.md && grep -qF 'variable is unset' docs/REFERENCE.md && grep -qF 'is warned about (the `warnings` of `checks
    34:grep -qF 'and under the one it names each line of the `checks` part' skills/ship/SKILL.md

### Call 72

Command:
    uv run --quiet --script scripts/sdlc.py accept 511
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Ship shows the warnings",
          "command": "grep -qF 'and under the one it names each line of the `checks` part' skills/ship/SKILL.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "483aa447088e486d0d31bdc94e4f6a23a51424ca",
      "problems": [],
      "warnings": []
    }

### Call 73

Command:
    git grep -n "irreversible\b.*approve\|approve.*parts\|accept --shipping\|accept NNN\|\"left\"\|\`left\`" -- README.md docs plugins/factory/README.md | head -20
Exit: 0
Output:
    docs/REFERENCE.md:1369:working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    plugins/factory/README.md:287:  touching an irreversible path its approver proposed no way back for, or with a bug proposed on a

### Call 74

Command:
    git grep -n "acceptance check" -- plugins/factory/README.md docs/FEATURES.md docs/PROCESS.md README.md | head -20; git grep -n "SDLC_FORK\|SDLC_CPUS" -- docs README.md plugins/factory/README.md | head
Exit: 0
Output:
    plugins/factory/README.md:113:  `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
    plugins/factory/README.md:199:  your yes the skill runs the acceptance checks not already passed on the build as it stands (the
    plugins/factory/README.md:203:  yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
    plugins/factory/README.md:258:  landing review kept, a carried fix, a stopped patch round), acceptance checks not already
    plugins/factory/README.md:266:  its one question shows what your yes approves, for each change: each acceptance check's name
    plugins/factory/README.md:269:  it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
    plugins/factory/README.md:669:  shows each change's steps as `person`, under `Person's steps` right after its acceptance checks,
    plugins/factory/README.md:751:| `precheck` | `build` | `factory.py precheck <NNN>`, which the supervisor or autopilot runs once the decision is in, for a change with a `checks.md`: its acceptance checks run when every command is on the read
    plugins/factory/README.md:1452:excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    plugins/factory/README.md:1548:its acceptance checks and skills' cases (`accept`, `cases` and `cases --skip`, never pre-approved,
    docs/CONTRIBUTING.md:79:./check.sh                                    # ruff, the formatter check, pytest -n "${SDLC_CPUS:-auto}" --dist worksteal, claude plugin validate --strict
    docs/CONTRIBUTING.md:90:none may depend on running alone or in order. `check.sh` runs as many workers as `SDLC_CPUS` when
    docs/REFERENCE.md:361:### The machine's share: `SDLC_CPUS`
    docs/REFERENCE.md:398:`SDLC_CPUS`, below: its share never shrinks with what it measured.
    docs/REFERENCE.md:403:command such a session runs, and the hand gate's check (`sdlc.py gate`) run with `SDLC_CPUS` set
    docs/REFERENCE.md:411:`SDLC_CPUS` only as the factory's own environment has it), and not ship's commands, a hand
    docs/REFERENCE.md:418:pytest -n "${SDLC_CPUS:-auto}"
    docs/REFERENCE.md:419:make -j"${SDLC_CPUS:-$(nproc)}"
    docs/REFERENCE.md:420:cargo build --jobs "${SDLC_CPUS:-0}"      # or a tool's own --jobs, -j or -n
    docs/REFERENCE.md:514:round's changed paths in `SDLC_CHANGED` (one a line) and the merge base in `SDLC_FORK`, falling

### Call 75

Command:
    sed -n 196,206p plugins/factory/README.md; sed -n 262,272p plugins/factory/README.md
Exit: 0
Output:
      way, and the board shows each change's place in it. After
      your yes the skill runs the acceptance checks not already passed on the build as it stands (the
      build's `precheck`), and any cases still unnoted, behind their own prompts, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, ejects a change the gate found at fault as your
      yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
      one your yes covered, runs the base branch's `[commands] build` once at the tip when a change
      calls for it (a path its `build_when` matches, or a `[review] sensitive` one, as `/sdlc:ship`
      does by hand), reusing an earlier landing's green build instead when the tip differs from it
      that didn't read), your `[land] probe` refusing it or not reading, the base branch's deploy, a
      config of its own that sets what a close runs, undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, each one not already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
      it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one), and the

### Call 76

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
      one your yes covered, runs'''
    new = '''  yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
      one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs'''
    assert old in s; s = s.replace(old, new)
    old = '''  its one question shows what your yes approves, for each change: each acceptance check's name
      and command, each one not already passed'''
    new = '''  its one question shows what your yes approves, for each change: each acceptance check's name
      and command, with a warning under one that names `git merge-base` (a signal too), each one not
      already passed'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    git grep -n "acceptance checks to run" -- docs plugins/factory/README.md README.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 77

Command:
    uv run --group dev ruff check scripts/sdlc.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_acceptance.py tests/test_train.py tests/test_land.py tests/test_prompts.py && uv run --group dev ruff format --check scripts/sdlc.py plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py tests/test_acceptance.py tests/test_train.py tests/test_land.py tests/test_prompts.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> scripts/sdlc.py:3949:9
         |
    3948 |     arg("--shipping", action="store_true", help=SHIPPING_HELP),
         -     arg("--base", help="the commit the change's own work sits on, given to the checks as "
         -         "SDLC_BASE; an ancestor of HEAD, else refused (default: the merge base)"),
    3949 +     arg(
    3950 +         "--base",
    3951 +         help="the commit the change's own work sits on, given to the checks as "
    3952 +         "SDLC_BASE; an ancestor of HEAD, else refused (default: the merge base)",
    3953 +     ),
    3954 | )
         |

    1 file would be reformatted, 6 files already formatted

### Call 78

Command:
    uv run --group dev ruff format scripts/sdlc.py && git diff --stat
Exit: 0
Output:
    1 file reformatted
     docs/REFERENCE.md                  |   8 ++-
     plugins/factory/README.md          |   5 +-
     plugins/factory/agents/builder.md  |   9 ++++
     plugins/factory/prompts/approve.md |   4 ++
     plugins/factory/scripts/factory.py |  39 ++++++++++++--
     plugins/factory/scripts/landing.py |  31 +++++++++--
     scripts/sdlc.py                    |  73 ++++++++++++++++++++++----
     skills/ship/SKILL.md               |   4 +-
     tests/test_acceptance.py           | 104 ++++++++++++++++++++++++++++++++++++-
     tests/test_land.py                 |  39 +++++++++++++-
     tests/test_prompts.py              |  42 +++++++++++++++
     tests/test_train.py                |  67 ++++++++++++++++++++++++
     12 files changed, 397 insertions(+), 28 deletions(-)
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 79

Command:
    uv run --group dev pytest -q tests/test_acceptance.py tests/test_prompts.py tests/test_modules.py tests/test_skills.py tests/test_defaults.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_preflight.py tests/test_windows.py
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 80

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 511
Exit: 1
Output:
    tests/test_suite_shape.py:57: AssertionError
    ___________________ test_ship_s_skill_stays_under_its_budget ___________________
    [gw5] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/511-checks-know-their-base/.venv/bin/python

        def test_ship_s_skill_stays_under_its_budget() -> None:
            """Every ship run reads `SKILL.md` whole: what only some runs need goes in a branch file.
            210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
            245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more. 254's
            pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""
            lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
    >       assert lines <= 488, f"ship's SKILL.md is {lines} lines"
    E       AssertionError: ship's SKILL.md is 490 lines
    E       assert 490 <= 488

    tests/test_skills.py:1394: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_skills.py::test_ship_s_skill_stays_under_its_budget - Asser...
    2 failed, 7586 passed, 69 skipped in 468.89s (0:07:48)

### Call 81

Command:
    python3 - <<'EOF'
    import textwrap
    p1 = """**Then the change's own acceptance checks,** the `## ` sections of its `checks.md`: proof that only a revert could break, kept out of the suite and rerun here because review fixes and a rebase may have touched what they check. They are `preflight`'s `checks` part from Step 0, which ran nothing."""
    p2 = """With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its command, as listed, with any line of the part's `warnings` naming it (a `git merge-base` check, which can fail as stacked: `"$SDLC_BASE"` is right), and only then run `sdlc.py accept <NNN> --shipping`, the same way. It has no rule here on purpose: an agent may have written those commands, so the person sees them above and answers the prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its command exits non-zero, times out, or leaves the working tree changed (`left`). **A failure stops here, as a failing gate does:** report each failing check's name, `output` and `left`. A problem in `checks.md` itself, which the `checks` part reports, stops here too."""
    for p in (p1, p2):
        w = textwrap.wrap(p, 100, break_on_hyphens=False, break_long_words=False)
        print(len(w)); print("\n".join(w)); print()
    EOF
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 82

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses tests/test_skills.py::test_ship_s_skill_stays_under_its_budget
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 34.47s

### Call 83

Command:
    uv run --quiet --script scripts/sdlc.py accept 511
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "Ship shows the warnings",
          "command": "grep -qF 'command, as listed, with each line of the part' skills/ship/SKILL.md && grep -qF '`warnings` naming it, and only then run `sdlc.py accept' skills/ship/SKILL.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "483aa447088e486d0d31bdc94e4f6a23a51424ca",
      "problems": [],
      "warnings": []
    }

### Call 84

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 511 2>&1 | tail -6
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 85

Command:
    git grep -n "SDLC_BASE" -- README.md docs plugins/factory/README.md plugins/factory/agents/builder.md skills/ship/SKILL.md plugins/factory/prompts
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 86

Command:
    ! git grep -n "merge-base" -- .sdlc/work/511-checks-know-their-base/checks.md
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 87

Command:
    git status --short
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 88

Command:
    git grep -n "SDLC_BASE" -- README.md docs plugins/factory/README.md plugins/factory/agents/builder.md skills/ship/SKILL.md plugins/factory/prompts
Exit: 75
Output:
    511-checks-know-their-base: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 89

Command:
    git grep -n "SDLC_BASE" -- README.md docs plugins/factory/README.md plugins/factory/agents/builder.md skills/ship/SKILL.md plugins/factory/prompts
Exit: 0
Output:
    docs/REFERENCE.md:1370:runs each from the change's checkout root. Every check `accept` runs is told `SDLC_BASE`, the
    docs/REFERENCE.md:1374:variable is unset. A check that compares with where the change began names `"$SDLC_BASE"`; one
    plugins/factory/README.md:204:  one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base branch's `[commands] build` once at the tip when a change
    plugins/factory/agents/builder.md:134:changed) names `"$SDLC_BASE"`, quoted, and never `git merge-base`. `sdlc.py accept` sets it for
    plugins/factory/agents/builder.md:138:`git diff --quiet "$SDLC_BASE" -- <file>`. To try a check by hand, set the value first:
    plugins/factory/agents/builder.md:139:`SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`. Keep the quotes: unset and unquoted,
    plugins/factory/agents/builder.md:140:`$SDLC_BASE` vanishes, and `git diff` compares against the index instead and passes silently.
    plugins/factory/prompts/approve.md:54:These acceptance checks can fail once a landing train stacks this change, though the change is right: ${checks}. For each, say whether it should be rewritten to compare against `"$$SDLC_BASE"` before it

### Call 90

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 511
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/511-checks-know-their-base/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 91

Command:
    grep -n "check_warnings" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:628:def check_warnings(checks: list[dict], warnings: list[str]) -> dict[str, str]:
    plugins/factory/scripts/landing.py:645:    line `sdlc.py` wrote of it, else None (`check_warnings()`, 511 R7), its person's steps
    plugins/factory/scripts/landing.py:705:    warned = check_warnings(checks, (pre.get("checks") or {}).get("warnings") or [])
    plugins/factory/scripts/factory.py:9549:        if warned := check_warnings(root, folder):
    plugins/factory/scripts/factory.py:11037:def check_warnings(root: Path, folder: Path) -> list[str]:

### Call 92

Command:
    uv run --group dev ruff check plugins/factory/scripts/landing.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py && uv run --group dev pytest -q tests/test_land.py::test_a_merge_base_check_is_warned_at_the_landing tests/test_land.py::test_land_question_says_checks_passed tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    ........................................................................ [ 39%]
    ........................................................................ [ 78%]
    .......................................                                  [100%]
    183 passed in 65.01s (0:01:05)

### Call 93

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/prompts/approve.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M tests/test_acceptance.py
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/511-checks-know-their-base/
    ?? tests/prompts/approve-checks-base.txt
    483aa447 Close 506-status-leaves-out-taken-nits

