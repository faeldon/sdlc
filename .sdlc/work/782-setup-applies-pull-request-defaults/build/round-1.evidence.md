# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f9fb6f52-3c01-4205-a331-e748a68cc1ad
Task: build

### Call 1

Command:
    ls .sdlc/work/782-setup-applies-pull-request-defaults/ && cat .sdlc/work/782-setup-applies-pull-request-defaults/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `uv run --quiet --script scripts/sdlc.py readiness` in this repo: `direct` `ok`, `admin: …`, and
      `complete` as before, since this repo sets `direct = "admin"`.
    - `uv run --quiet --script scripts/sdlc.py pr-check --setup` in this repo: the `auto-merge waits on`
      line is `met` (`main`'s ruleset requires `linux` and `windows`). `pr_defaults` holds `offer: null`
      if auto-merge is already allowed, and the exit is the same as before the change.
    - **The person's:**
      - `/sdlc:setup` on a scratch repo on GitHub, owned by an admin account, with *Allow auto-merge*
        off and no ruleset. The landing question shows the defaults, and a `pr` answer's WAIT names the
        clause. After the yes the setting is on in the repo's settings, and the report says auto-merge
        has nothing to wait on.
      - Run it again with a `pull_request` rule requiring one review: the line reads `met`.
      - Then a repo already on `land = "pr"` with `direct` unset, after a version bump: the nudge
        shows, the yes/no question is asked once, and a no writes `direct = "none"`. The next run asks
        nothing.
      - `sdlc.py run-cases` for the `setup` case, a paid run.

    ?? .sdlc/work/
    6b13a098 Close 777-three-repeated-pieces-said-once
    baea49d2 The held-entry rename and the cost rows are each read by one function, and a check that can't matter is gone
    90926044 Close 778-tests-catch-what-they-miss-today

### Call 2

Command:
    grep -n "DIRECT_FLOORS\|def direct_reading\|def land_unchosen\|land_unchosen\|def setup_nudge\|def cmd_readiness\|def _apply_config" scripts/*.py scripts/trackers/*.py | head -50; wc -l scripts/sdlc.py scripts/land_change.py scripts/trackers/github.py
Exit: 0
Output:
    scripts/land_change.py:1303:def direct_reading(
    scripts/sdlc.py:438:        # Where `land` is `pr`, the lowest GitHub role (`DIRECT_FLOORS`) close also offers `yes,
    scripts/sdlc.py:532:DIRECT_FLOORS = ROLES[2:]
    scripts/sdlc.py:744:def _apply_config(cfg: dict, data: dict) -> list[str]:
    scripts/sdlc.py:799:                if value in DIRECT_FLOORS:
    scripts/sdlc.py:802:                    warnings.append(f"git.direct must be {', '.join(DIRECT_FLOORS[:-1])} or "
    scripts/sdlc.py:803:                                    f"{DIRECT_FLOORS[-1]}, got {value!s}")  # fmt: skip
    scripts/sdlc.py:16168:def land_unchosen(root: Path) -> bool:
    scripts/sdlc.py:16237:def cmd_readiness(root: Path) -> int:
    scripts/sdlc.py:16246:    (`land_unchosen()`); `setup_nudge()` shares both rules."""
    scripts/sdlc.py:16366:        if land_unchosen(root):
    scripts/sdlc.py:17202:    """Whether `drift()` found anything setup would draft from: with `land_unchosen()`, the rule
    scripts/sdlc.py:17217:def setup_nudge(root: Path) -> str | None:
    scripts/sdlc.py:17220:    `drift_pending()` or the landing question still unasked (`land_unchosen()`, 603). None when
    scripts/sdlc.py:17239:        return line if land_unchosen(root) or drift_pending(drift(root)) else None
       18532 scripts/sdlc.py
        2004 scripts/land_change.py
        1888 scripts/trackers/github.py
       22424 total

### Call 3

Command:
    sed -n 425,450p scripts/sdlc.py; sed -n 520,540p scripts/sdlc.py; sed -n 744,830p scripts/sdlc.py; sed -n 16160,16420p scripts/sdlc.py
Exit: 0
Output:
            # The refresh waiting on its pull request (554), which setup goes on with before anything.
            "proposal": _setup_proposed(root),
            # The paths setup owns with uncommitted changes, which its report names the commit for.
            "uncommitted": setup_uncommitted(root),
            "items": items,
            "candidates": detect_candidates(root),
            "permissions": {
                "file": SETTINGS,
                "rules": ALLOW_RULES,
                "missing": [r for r in ALLOW_RULES if r not in _allowed(root)],
            },
            # The `ask` rule setup offers as its own question, default no (428), and whether it's there.
            "ask": {"file": SETTINGS, "rules": ASK_RULES, "present": asked},
            # The host's answer, and the object setup merges into the shared settings for it.
            "attribution": {"value": cfg["git"]["attribution"], "merge": merge},
            # What setup copies from, when the repo has none of its own.
            "defaults": {key: str(DEFAULTS_DIR / name) for key, name in HOST_DOCS.items()},
            # The issue forms setup offers a repo tracked on GitHub, where each goes, and whether it is
            # there already: one that is, is the host's, never written over.
            "issue_forms": {

### Call 4

Command:
    sed -n 17195,17250p scripts/sdlc.py; sed -n 1280,1400p scripts/land_change.py
Exit: 0
Output:
        """Land the change directly (682): refuse what no yes named, a role that no longer qualifies,
        a local base ahead of the remote's, a change behind it, and what refuses either way to land
        (`_landing_refusals()`); then, under `_main_lock()`, build its `Close` commit on the change's
        own without moving a branch and record it, and with the lock free push it (`_push_direct()`).
        Nothing here moves before that push. Never a rebase: ship's gate and review ran on this base."""
        ran = sdlc.closing._commands(c.shown)
        commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
        if c.asked != _direct_key(ran, commit):
            return sdlc.closing._refuse(c, "--approved isn't the key `--check` printed with "
                                        f"`{DIRECT_ANSWER}`: it names another deploy or cleanup, or "
                                        f"{c.branch} moved since the question. Nothing was written: "
                                        "close --check again and ask")  # fmt: skip
        _direct_offer(c)
        if not (c.direct or {}).get("offered"):
            why = (c.direct or {}).get("why") or f"[git] direct isn't set on {c.trunk}"
            return sdlc.closing._refuse(c, f"a direct landing isn't offered: {why}. Nothing was "
                                        "written; `yes` proposes it")  # fmt: skip
        found = sdlc.closing._local_ahead(c)
        if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, commit) is None:
            found.append(

### Call 5

Command:
    grep -n "def \|auto_merge\|auto-merge" scripts/land_change.py | sed -n 1,400p | grep -n "pr_check\|_required_line\|auto\|advice\|def _pr\|setup" 
Exit: 0
Stages: 0 0 0
Output:
    26:455:def _proposal_refusals(c: sdlc.closing._Close) -> list[str]:
    28:490:def _pr_register(c: sdlc.closing._Close, at: str) -> dict:
    29:499:def _pr_tree(main: Path, commit: str, folder: str, files: dict[str, str]) -> tuple[str, str | None]:
    31:540:def _pr_commit(
    38:718:def _pr_text(c: sdlc.closing._Close) -> tuple[str, str]:
    41:783:def _propose(c: sdlc.closing._Close) -> int:
    44:859:    proposed, auto-merge or not."""
    45:872:            "number": said["number"], "auto_merge": said["auto_merge"],
    46:885:        k: said[k] for k in ("number", "url", "auto_merge", "why")}})  # fmt: skip
    48:893:    if c.report["pr"].get("auto_merge"):
    49:896:        c.report["next"] = (f"auto-merge is off: once it is approved and its checks pass, "
    51:901:    """Say how the pull request stands, turning auto-merge on when it is off: never a failed close,
    52:906:    if not answer["auto_merge"]:
    53:911:        answer.update(auto_merge=said["auto_merge"], why=said["error"] or said["why"])
    54:912:        c.report["pr"].update(auto_merge=answer["auto_merge"], why=answer["why"])
    90:1785:def _required_line(found, trunk: str, named: list[str], unread: str | None) -> dict:
    96:1869:def land_advice(facts: dict) -> tuple[str | None, str]:
    98:1913:def cmd_pr_check(root: Path, setup: bool = False) -> int:
    99:1978:    auto = f'turn on "Allow auto-merge" {settings}, or merge each one by hand (Rebase and merge)'
    100:1987:        _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),

### Call 6

Command:
    sed -n 1700,2004p scripts/land_change.py
Exit: 0
Output:
        deletes = allows.get("delete_branch")
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("merged branches deleted", deletes, unread if deletes is None else delete),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
        report = {"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}
        # Whether a direct landing is offered, as close's `--check` reads it, and only where close
        # would go the pull request's way, by the base branch's committed `land` (686 R1).
        through = trunk and not based and sdlc._base_land(main, cfg) == "pr"
        report["direct"] = direct_reading(main, cfg, trunk, remote, tip) if through else None
        if setup:
            facts = _land_facts(found, trunk, away, target)
            recommend, because = land_advice(facts)
            report |= {"facts": facts, "recommend": recommend, "recommend_why": because,
                       "assumed": assumed}  # fmt: skip
        sdlc.closing._emit(report, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0

### Call 7

Command:
    grep -n "def \|_requires_pr" scripts/trackers/github.py | grep -n "required_checks\|_requires_pr\|permission\|def proposal\|def _gh\|land_facts\|def unavailable\|protect\|ruleset\|_repo\b\|def _api" 
Exit: 0
Stages: 0 0
Output:
    5:200:def protected_checks(protection: object) -> set[str]:
    7:230:def proposal_of(pr: dict) -> dict:
    13:312:    def _gh(
    14:330:    def unavailable(self) -> str | None:
    21:429:    def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
    24:488:    def land_facts(self, base: str, since: str, timeout: float, enough: int = 2) -> dict:
    25:511:            facts["requires_pr"], unread = self._requires_pr(repo, branch, facts["protected"],
    26:527:    def permission(self, timeout: float) -> dict:
    27:541:    def _requires_pr(
    28:563:    def required_checks(self, base: str, timeout: float) -> dict:
    37:762:    def _named_repo(self, url: str) -> str | None:
    38:767:    def _alias_repo(self, url: str) -> str | None:

### Call 8

Command:
    sed -n 1,60p scripts/trackers/github.py; sed -n 180,240p scripts/trackers/github.py; sed -n 300,620p scripts/trackers/github.py
Exit: 0
Output:
                if not isinstance(rows, list):
                    return None, False, said or "GitHub listed no commits"
                for row in (r for r in rows if isinstance(r, dict)):
                    login = (row.get("author") or {}).get("login")
                    email = ((row.get("commit") or {}).get("author") or {}).get("email")
                    if login and not login.endswith("[bot]"):
                        people.add(login)
                    elif not login and email:
                        people.add(email)
                if len(rows) < LAND_PAGE or len(people) >= enough:
                    return len(people), False, None
            return len(people), True, None

        def owns(self, change: dict) -> str | None:
            """Why issue `change["id"]` isn't the one this change was numbered from, or None when it
            is: a pull request that says `Closes #N` for a number that came from anywhere else would
            close somebody's issue as it merged. Reads the network."""
            if self._change_issue(change):
                return None
            return f"no issue #{int(change['id'])} labelled {ARCHIVE_LABEL} and marked for it"

### Call 9

Command:
    grep -ln "rules/branches\|required_checks\|viewerPermission" tests/*.py; grep -n "def test_pr_check_s_advice_never_fails_it\|def test_.*required\|viewerPermission\|rules/branches" tests/test_pull_request.py tests/test_land_direct_train.py tests/test_direct_landing.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/fake_gh.py
    tests/test_archive.py
    tests/test_direct_landing.py
    tests/test_land_direct_train.py
    tests/test_pull_request.py
    tests/test_pull_request.py:3152:def test_pr_check_has_no_required_checks_line_unnamed(tmp_path, fake, remote, capsys) -> None:
    tests/test_pull_request.py:3321:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    tests/test_land_direct_train.py:43:    return fake.ran("repo", "view", "--json", "viewerPermission")
    tests/test_direct_landing.py:79:        assert not fake.ran("repo", "view", "--json", "viewerPermission")
    tests/test_direct_landing.py:91:    assert not fake.ran("repo", "view", "--json", "viewerPermission")
    tests/test_direct_landing.py:192:    assert len(fake.ran("repo", "view", "--json", "viewerPermission")) == 2

### Call 10

Command:
    cat tests/fake_gh.py | head -400; wc -l tests/fake_gh.py
Exit: 0
Output:
        if args[0] == "api" and "--method" in args and "/issues/comments/" in " ".join(args):
            # A comment edited by its database id (558), its edit time the clock's next tick (590).
            # FAKE_GH_FAIL=comment-edit refuses it, nothing changed (737).
            if fail == "comment-edit":
                warn("boom: the comment wasn't edited")
                done(1)
            wanted = next(a for a in args if "/issues/comments/" in a).rsplit("/", 1)[1]
            for i in st["issues"]:
                for c in i.get("comments") or []:
                    if (c.get("url") or "").endswith(f"#issuecomment-{wanted}"):
                        c["body"] = json.loads(read_stdin())["body"]
                        st["clock"] = st.get("clock", 0) + 1
                        c["updatedAt"] = f"2026-10-26T00:{st['clock']:04d}"
                        done(out="{}")
            warn("Not Found (HTTP 404)")
            done(1)
        if args[0] == "api" and any(a.startswith("repos/") and "/issues/comments?" in a for a in args):
            # Every issue's comments in REST's shape (590), those updated at `since` or after, in
            # pages of FAKE_GH_PAGE, printed as `gh api --paginate` prints them: one array after
         641 tests/fake_gh.py

### Call 11

Command:
    sed -n 400,641p tests/fake_gh.py
Exit: 0
Output:
        if args[:2] == ["issue", "view"]:
            i = find(args[2])
            if i is None:
                done(1)
            keys = args[args.index("--json") + 1].split(",")
            out = shaped(i, keys)
            if "blockedBy" in out:
                # As gh gives it: a GraphQL connection, not a list.
                links = i.get("blockedBy") or []
                out["blockedBy"] = {"nodes": [{"number": x} for x in links], "totalCount": len(links)}
            # And the fields in gh's shapes: objects, not the names the state keeps.
            if "milestone" in out:
                out["milestone"] = {"title": i["milestone"]} if i.get("milestone") else None
            if "projectItems" in keys:
                out["projectItems"] = [{"title": p} for p in i.get("projects") or []]
            if "assignees" in out:
                out["assignees"] = [{"login": a} for a in i.get("assignees") or []]
            done(out=json.dumps(out))
        warn("unexpected: " + " ".join(args))
        done(2)

### Call 12

Command:
    sed -n 1,140p tests/test_pull_request.py | head -150; grep -n "^def \|^@pytest.fixture" tests/test_pull_request.py | sed -n 1,400p | grep -n "pr_check\|fixture\|def fake\|def remote\|def _pr_check\|setup" | head -60
Exit: 0
Stages: 0 0 0 0
Output:
    def _remote_asks(monkeypatch) -> list[tuple[str, ...]]:
        """Every `closing._ask_remote` call from here on, its arguments, each still made: a bounded
    24:324:@pytest.fixture
    25:325:def fake(gh, tmp_path):
    47:689:@pytest.fixture
    48:690:def remote(tmp_path, monkeypatch) -> Path:
    166:3083:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    167:3091:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    168:3129:def test_pr_check_says_whether_github_requires_the_named_checks(
    169:3152:def test_pr_check_has_no_required_checks_line_unnamed(tmp_path, fake, remote, capsys) -> None:
    173:3192:def test_pr_check_names_each_prerequisite_unmet(
    182:3273:def test_pr_check_s_numbers_stand_above_every_one_history_used(
    183:3290:def test_pr_check_s_numbers_are_unknown_when_github_can_t_say(
    184:3306:def test_pr_check_s_register_is_met_on_issues_alone(tmp_path, fake, remote, capsys) -> None:
    185:3321:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    186:3335:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    200:3527:def _for_setup(root: Path, capsys) -> tuple[int, dict, dict]:
    202:3539:def test_pr_check_for_setup_reads_the_facts_and_recommends(tmp_path, fake, remote, capsys) -> None:
    203:3564:def test_pr_check_for_a_first_setup_judges_the_config_it_would_write(
    204:3587:def test_pr_check_s_base_branch_the_remote_lacks(tmp_path, fake, capsys) -> None:

### Call 13

Command:
    sed -n 320,360p tests/test_pull_request.py; sed -n 685,720p tests/test_pull_request.py; sed -n 3080,3200p tests/test_pull_request.py; sed -n 3315,3360p tests/test_pull_request.py; sed -n 3520,3600p tests/test_pull_request.py
Exit: 0
Output:
        assert code == (1 if register else 0) and out["facts"]["base"] == "main"
        assert _untouched(root, remote, fake) == before
        assert not (root / ".sdlc" / "config.toml").exists()
        code, out, by_name = _pr_check(root, capsys)
        assert code == 1 and by_name["tracker"]["state"] == "unmet", "without --setup, as it is"


    def test_pr_check_s_base_branch_the_remote_lacks(tmp_path, fake, capsys) -> None:
        """603 R6: a remote with no base branch yet is said so, with the push it needs first, never
        as behind or with a pull."""
        root = _repo(tmp_path, READY, remote=False)
        bare = _bare(tmp_path)
        bare.parent.mkdir(parents=True)
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
        _git(root, "remote", "add", "origin", str(bare))
        code, _, by_name = _pr_check(root, capsys)
        line = by_name["base branch"]
        assert code == 1 and line["state"] == "unmet", line
        assert "origin has no main yet" in line["do"] and "push" in line["do"], line
        assert "behind" not in line["do"] and "git pull" not in line["do"], line

### Call 14

Command:
    sed -n 3050,3082p tests/test_pull_request.py; grep -n "ADVICE\|ASKED" tests/*.py | head -30
Exit: 0
Stages: 0 0
Output:
    tests/test_archive.py:2977:    line, missing = sdlc.closing._lead_line(late, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:3000:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:3024:    line, missing = sdlc.closing._lead_line(stalled, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:3057:    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:3079:    line, _ = sdlc.closing._lead_line(root, name, folder, text, False, [IDLE_ASKED])
    tests/test_archive.py:3084:        line, missing = sdlc.closing._lead_line(root, name, folder, text, True, [IDLE_ASKED])
    tests/test_archive.py:3096:    events = [IDLE_ASKED, ASKED]
    tests/test_deploy_lifecycle.py:328:ASKED = {
    tests/test_deploy_lifecycle.py:334:    """Whether a function reads a deploy's state: it calls one of the readers `ASKED` names, takes
    tests/test_deploy_lifecycle.py:338:    return bool(lifecycles.called(fn) & ASKED or keys & {"deploy", "deploys"} or named)
    tests/test_factory_loop.py:2569:REASKED = (
    tests/test_factory_loop.py:2583:    _build_report(root, 1, REASKED)
    tests/test_factory_loop.py:2591:    _build_report(root, 2, REASKED.replace("at 50?", "at 50 or 100, as before?"))
    tests/test_factory_loop.py:2597:    seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
    tests/test_factory_seed.py:2767:ASKED = "Does the drawer fit? Recommended, not decided: yes. It fits."
    tests/test_factory_seed.py:2772:    "plain": (MARK, [(ASKED, "try it on a phone", False)], []),
    tests/test_factory_seed.py:2796:        [(ASKED, "try it on a phone", True)],
    tests/test_factory_seed.py:2801:        [(ASKED, "try it on a phone", True)],
    tests/test_factory_seed.py:2806:        [(ASKED, "try it on a phone", False)],
    tests/test_factory_seed.py:2811:        [(ASKED, "try it on a phone", False)],

### Call 15

Command:
    grep -rn "required_checks\b\|required_checks(" --include=*.py --include=*.md . | grep -v "^./.sdlc/work" | grep -v "required_status_checks" | head -30
Exit: 0
Output:
    docs/CONTRIBUTING.md:701:- `required_checks(base, timeout)`: each check the host requires before a pull request merges
    .sdlc/work/782-setup-applies-pull-request-defaults/runs/spec-draft.md:151:  `required_checks()`'s names, from the same GETs. `reviews` is the largest
    .sdlc/work/782-setup-applies-pull-request-defaults/runs/spec-draft.md:156:`required_checks()` becomes the `checks` half of `merge_requirements()`, so `_required_line()` and
    .sdlc/work/782-setup-applies-pull-request-defaults/spec.md:151:  `required_checks()`'s names, from the same GETs. `reviews` is the largest
    .sdlc/work/782-setup-applies-pull-request-defaults/spec.md:156:`required_checks()` becomes the `checks` half of `merge_requirements()`, so `_required_line()` and
    scripts/land_change.py:1789:    both read; else unknown, with why. Read through the tracker's `required_checks()`, GETs
    scripts/land_change.py:1792:    if unread or not hasattr(found, "required_checks"):
    scripts/land_change.py:1794:    read = found.required_checks(trunk, LAND_FACTS_TIMEOUT)
    scripts/trackers/github.py:563:    def required_checks(self, base: str, timeout: float) -> dict:

### Call 16

Command:
    grep -rn "required_checks\b\|\.permission(\|_requires_pr\|\"pr-check\"\|pr_check" tests/*.py | grep -v "def test_pr_check\|_pr_check(root" | head -30; sed -n 690,715p docs/CONTRIBUTING.md
Exit: 0
Output:
      `authors` the distinct people with commits on `base` since `since` (an ISO time), read until the
      window ends or `enough` are seen, `capped` when a bound on the reads stopped it short of both,
      and `why` the reason under each fact's name that couldn't be read, which is then None.
      A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check --setup`
      calls it; a tracker without it gives every fact as None;
    - `required_checks(base, timeout)`: each check the host requires before a pull request merges
      into `base`, read and never set, each call within `timeout` seconds: `{names, whole, why}`,
      `whole` when every source of them was read, so a name not in `names` isn't required, else `why`
      (708). Only `pr-check`'s `required checks` calls it; a tracker without it reads `unknown`;
    - `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
      `read`, `triage`, `write`, `maintain` or `admin`, or None with `why` for anything else, a failed
      read or one past `timeout` seconds. Close reads it, in the run itself, to offer a direct landing
      where `[git] direct` names a floor (682); a tracker without it offers none.

    `/sdlc:review-pr` needs five more, and refuses a tracker without them:

    - `pull(ref, into=None)`: one pull request by its number or its link: `{repo, number, url, author,
      title, body, state, base, head, draft, auto_merge}`, or `{why}` when it can't be read or no remote
      here is its repo's. With `into`, two ref names, it also fetches the head into the first and the
      base branch into the second, and moves no other ref;

### Call 17

Command:
    wc -l skills/setup/*.md && sed -n 1,400p skills/setup/SKILL.md
Exit: 0
Output:
    default and why, and anything the human still has to do (a `<` line left in a doc, `gh auth
    login`); after a refresh or a reset, what was taken and what was left in `report` and why. End with
    each commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for
    the human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
    below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:

    ```
    git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
    ```

    Then the next step: `/sdlc:intent` for the first change.

    ## Out of scope

    - Pushing the base branch, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
    - Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
    - Writing templates in `.sdlc/templates/`. The plugin's are generic; a repo adds its own later.
    - Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
    - Recording the profile. The answers steer the drafts; no config key keeps them.

### Call 18

Command:
    cat skills/setup/drafts.md; cat skills/setup/pull-request.md
Exit: 0
Output:
    ```

    Never pass an `approves` from an earlier question, or one nobody answered.

    - Exit 0 with `state` `proposed`: the pull request is open and waiting, and the files here are as the
      base branch has them again. `refs/sdlc/proposed/` keeps the commit.
    - Exit 0 with `state` `merged`: it is in the base branch here, and nothing was committed.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there, and opens no
      second pull request.

    ## Step 6

    For a refresh that waits, give `pr.url`, its approvals and checks, and `then` as printed, in place of
    the commit's `sha`. With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with
    *Rebase and merge*, never squash or a merge commit. Say that the files come back here when it has
    merged and `/sdlc:setup` has run again, and that `drift` and `readiness` read as before until then.
    With `left`, name the files edited since, left as they are.

    For one just finished, say the base branch here holds it. With `uncounted`, say what the next
    retrospective will read it as. With `branch_left` or `proposal_left`, say what is still there and why.

### Call 19

Command:
    grep -n "direct" tests/test_config_resolution.py | head; grep -n "land_unchosen\|def test_an_unchosen_land\|def test_a_release_that_changed_nothing" tests/*.py | head; grep -n "^def test\|^def _\|^[A-Z_]* = " tests/test_land_direct_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    316:def _asked(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
    323:def _begin(root, capsys, by: str = "person", way: str | None = "direct", names=("001", "002")):
    328:def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
    358:def test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session(
    378:def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:
    397:def _direct_train(tmp_path, capsys, config: str = lp.PR + DIRECT_ROLE):
    405:def _closes(calls: list[list[str]]) -> list[list[str]]:
    410:def _body(repo, sha: str) -> str:
    414:def test_a_direct_train_lands_each_change_with_no_pull_request(
    456:def _at_close(root, capsys) -> dict:
    463:def test_a_direct_train_stops_rather_than_proposing(
    503:def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
    533:def _stopped_after_the_push(root, capsys, monkeypatch) -> None:
    548:def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
    572:def test_a_lost_race_stops_the_direct_train_cleanly(
    609:def test_stop_and_eject_leave_a_change_handed_to_close(
    629:def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
    649:def _marked(reading, capsys, monkeypatch) -> None:
    665:def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
    684:def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 20

Command:
    sed -n 1,102p tests/test_land_direct_train.py; grep -rn "git.direct must\|DIRECT_FLOORS\|\"direct\"" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_autopilot.py:4094:    readings = {"decisions": {}, "verdicts": {"next": "direct", "round": 2}}
    tests/test_direct_landing.py:31:    key = shown["direct"]["approves"]
    tests/test_direct_landing.py:32:    return pr._close(root, "001", capsys, monkeypatch, way="direct", approved=key, **flags)
    tests/test_direct_landing.py:74:        said = out["direct"]
    tests/test_direct_landing.py:78:        assert "direct" not in out and "land it directly" not in out["question"], out
    tests/test_direct_landing.py:90:    assert code == 0 and "direct" not in out and out["land"] == "pr", out
    tests/test_direct_landing.py:97:    said = {k: out["direct"][k] for k in ("floor", "role", "offered", "why")}
    tests/test_direct_landing.py:115:        assert code == 0 and out["direct"]["role"] == role, (said, out)
    tests/test_direct_landing.py:116:        assert out["direct"]["offered"] is offered, (said, out)
    tests/test_direct_landing.py:117:        assert (out["direct"]["why"] is None) is offered, (said, out)
    tests/test_direct_landing.py:134:    assert code == 0 and after["direct"]["offered"] is False, after
    tests/test_direct_landing.py:157:    question, direct = out["question"], out["direct"]
    tests/test_direct_landing.py:188:        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    tests/test_direct_landing.py:219:    key = (shown.get("direct") or {}).get("approves") or "0" * 16
    tests/test_direct_landing.py:228:    code, out = pr._close(root, "001", capsys, monkeypatch, way="direct", **flags)
    tests/test_direct_landing.py:245:        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    tests/test_direct_landing.py:264:        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    tests/test_direct_landing.py:283:        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    tests/test_direct_landing.py:308:        root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
    tests/test_direct_landing.py:337:    assert code == 0 and out["way"] == "direct", out

### Call 21

Command:
    grep -n "c\.direct\|\"direct\"\]" scripts/*.py plugins/factory/scripts/*.py | head -30; sed -n 60,120p tests/test_direct_landing.py
Exit: 0
Output:
    @pytest.mark.parametrize("floor", ["write", "maintain", "admin"])
    def test_direct_is_offered_by_rank_and_never_on_an_unknown_role(
        tmp_path, fake, remote, capsys, monkeypatch, floor
    ) -> None:
        """R5: offered at or above the floor (`read` < `triage` < `write` < `maintain` < `admin`),
        never below it, and never on a role GitHub didn't give: another word, or a failed read."""
        root = pr._repo(tmp_path, pr.PR + f'direct = "{floor}"\n')
        pr._shipped(root)
        rank = ("read", "triage", "write", "maintain", "admin")
        for said in (*ROLES, "OWNER", "fail"):
            fake.set(role=said)
            code, out = _check(root, capsys, monkeypatch)
            role = said.lower() if said in ROLES else None
            offered = role is not None and rank.index(role) >= rank.index(floor)
            assert code == 0 and out["direct"]["role"] == role, (said, out)
            assert out["direct"]["offered"] is offered, (said, out)
            assert (out["direct"]["why"] is None) is offered, (said, out)
            assert ("land it directly" in out["question"]) is offered, (said, out)

### Call 22

Command:
    grep -rn "\[\"direct\"\]\|git.direct\|'direct'\]" scripts plugins/factory/scripts | grep -v "entry\[\"direct\"\]\|c.entry" | head -20
Exit: 0
Stages: 0 0 0
Output:
    scripts/closing.py:2015:    change["direct"] = c.state == "direct"
    scripts/land_change.py:1319:    floor = at["git"]["direct"]
    scripts/land_change.py:1669:            report["direct"] = dict(c.direct)
    scripts/land_change.py:1720:        report["direct"].update(approves=_direct_key(ran, commit), preview=_direct_preview(c, ran))
    scripts/land_change.py:1997:    report["direct"] = direct_reading(main, cfg, trunk, remote, tip) if through else None
    scripts/sdlc.py:802:                    warnings.append(f"git.direct must be {', '.join(DIRECT_FLOORS[:-1])} or "
    plugins/factory/scripts/landing.py:1172:        new["direct"] = True
    plugins/factory/scripts/landing.py:1439:# there (`git.direct`, 682), so an earlier
    plugins/factory/scripts/landing.py:4488:    mine["direct"] = {"commits": _own_commits(root, state["base"])}
    plugins/factory/scripts/factory.py:17637:    arg("--way", choices=["direct"], help="with --begin: land each change directly (686)"),

### Call 23

Command:
    grep -rln "git.direct must\|direct = " tests/ | head; grep -rn "git.direct must" tests/ | head
Exit: 0
Stages: 1 0
Output:
    tests/test_land_checks.py
    tests/test_register_github.py
    tests/test_proposal_lifecycle.py
    tests/test_config_resolution.py
    tests/test_hand_gate.py
    tests/test_land_direct_train.py
    tests/test_skills.py
    tests/test_direct_landing.py

### Call 24

Command:
    grep -n "direct = " tests/test_config_resolution.py; grep -n "direct" tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
    725:    text = "" if value is None else f"[git]\ndirect = {value}\n"
    201:        "docs.direction",
    261:    assert post.get("name") == skill.parent.name, "the directory is what the invocation uses"
    807:        # 682 R20: `yes, land it directly` carries its own key.
    808:        f"{script} --way direct --approved <direct.approves>",
    811:    assert "`yes, land it directly`, with `direct.preview`" in step2
    1065:    `_push_direct()` (682), of a direct landing's `Close` to the base branch alone, whatever
    1071:    only when `git.push` names it, behind the question it already asks; and by `_push_direct()`,
    1072:    called only by `_land_direct()`, which pushes a direct landing's `Close` to `refs/heads/<base>`
    1073:    alone whatever `git.push` says, behind close's own answer `yes, land it directly` (682), or a
    1074:    factory train's `yes, land directly`, which approves one such push for each change in its

### Call 25

Command:
    sed -n 700,745p tests/test_config_resolution.py; sed -n 830,920p tests/test_setup_lifecycle.py
Exit: 0
Output:
        _record(repo)
        assert sdlc.setup_nudge(repo) is None, "once setup records, the nudge goes"


    def test_a_release_that_changed_a_default_nudges_until_setup_records(
        repo: Path, plugin: Path, monkeypatch
    ) -> None:
        """R2, R4: a changed default under an older record keeps today's line until `record` runs;
        no config, no record and an unreadable record keep their own."""
        assert "no record" in sdlc.setup_nudge(repo)
        _record(repo)
        assert sdlc.setup_nudge(repo) is None
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
        _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
        assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
        _record(repo)
        assert sdlc.setup_nudge(repo) is None
        manifest = repo / ".sdlc" / "setup.json"
        manifest.write_text("{not json", encoding="utf-8")
        assert sdlc.setup_nudge(repo).endswith("/sdlc:setup")

### Call 26

Command:
    grep -rn "land pull\|\"land\"\]\|name\"\] == \"land\"\|through pull requests on GitHub\|not chosen: setup" tests/*.py | head; grep -rn "land = \"pr\"\|land=\"pr\"" evals/ | head
Exit: 0
Stages: 1 0
Output:
    tests/test_direct_landing.py:90:    assert code == 0 and "direct" not in out and out["land"] == "pr", out
    tests/test_direct_landing.py:96:    assert code == 0 and out["land"] == "pr", out
    tests/test_board.py:2324:    landing = [c for c in factory_cards if (c.get("progress") or {}).get("kind") == "land"]
    tests/test_factory_gate.py:965:    assert [json.loads(x)["level"] for x in use] == ["land"], use
    tests/test_factory_gate.py:3342:    step, level, _ = factory.REMOTE_LOCAL["land"]
    tests/test_gate_queue.py:787:        assert lines[at + 1].split()[:5] == ["1.", NAME, "gate", "(7)", "land"], lines[at + 1]
    tests/test_hand_gate.py:1370:            [sys.executable, "-c", WAIT_TURN, str(FACTORY_PY), str(repo), "land"],
    tests/test_land_base.py:1665:    assert factory.load_config(root)[0]["land"]["behind"] == 20, "the default"
    tests/test_land_base.py:1671:    assert factory.load_config(root)[0]["land"]["behind"] == 20, "never the change's own"
    tests/test_land_base.py:1679:        assert cfg["land"]["behind"] == 20, bad

### Call 27

Command:
    grep -rn "land_unchosen\|\"land\", \"missing\"\|i\[\"name\"\] == \"land\"\|== \"land\"" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_board.py:2110:    assert card["progress"]["kind"] == "land" and _states(card) == LANDS["resolve"]
    tests/test_board.py:2324:    landing = [c for c in factory_cards if (c.get("progress") or {}).get("kind") == "land"]
    tests/test_board.py:3375:    assert progress["kind"] == "land" and progress["step"] == step
    tests/test_board.py:3440:    assert card["column"] == "landing" and card["progress"]["kind"] == "land"
    tests/test_factory_agent.py:1608:    assert factory.purpose_of("land-review", "code", None, 1, 2, [land]) == "land"
    tests/test_factory_agent.py:1610:    assert factory.purpose_of("resolve", "builder", None, 1, 1, [resolve]) == "land"
    tests/test_factory_gate.py:3093:    if how == "land":
    tests/test_factory_gate.py:3162:    elif pair == "land":
    tests/test_hand_gate.py:1386:    assert min(got)[1] == "land", got
    tests/test_gate_queue.py:299:        assert ticket["change"] == "008-x" and ticket["level"] == "land", ticket

### Call 28

Command:
    grep -rn "\"land\"" tests/test_setup*.py tests/test_readiness*.py 2>/dev/null | head; ls tests | grep -i "setup\|readi"
Exit: 0
Stages: 0 0
Output:
    tests/test_readiness.py:546:    item = _by_name(root, capsys)["land"]
    tests/test_readiness.py:558:    item = _by_name(root, capsys)["land"]
    tests/test_readiness.py:566:    assert "land" not in _items(out) and out["complete"] is True
    tests/test_readiness.py:568:    assert "land" not in _items(_readiness(_repo(tmp_path / "bare"), capsys))
    test_pr_reading.py
    test_readiness.py
    test_setup_lifecycle.py

### Call 29

Command:
    sed -n 1,80p tests/test_readiness.py | grep -n "def \|^import\|^from\|= " | head -30; sed -n 520,575p tests/test_readiness.py
Exit: 0
Output:
        root = _set_up(tmp_path, capsys)
        _on_github(root, value)
        item = _by_name(root, capsys)["land"]
        assert item["status"] == "ok" and item["detail"].startswith(f"{value}:"), item


    def test_a_local_tracker_gets_no_land_item(tmp_path: Path, capsys) -> None:
        """603 R1: off GitHub nothing is asked, and `complete` is what it was."""
        root = _set_up(tmp_path, capsys)
        out = _readiness(root, capsys)
        assert "land" not in _items(out) and out["complete"] is True
        (tmp_path / "bare").mkdir()
        assert "land" not in _items(_readiness(_repo(tmp_path / "bare"), capsys))


    @pytest.mark.portable
    def test_each_task_file_is_read_once_under_the_name_the_folder_holds(tmp_path: Path) -> None:
        """741 (nit 2026-12-30-68): a case-insensitive disk answers `makefile` and `Justfile` for a
        `Makefile` and a `justfile`, so each task is listed once, from the file as it is named."""
        root = tmp_path / "repo"

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_config_resolution.py")
    s = p.read_text()
    old = """    (None, None), ('"admin"', "admin"), ('"maintain"', "maintain"), ('"write"', "write"),
        ('"triage"', None), ('"read"', None), ('"owner"', None), ("true", None), ("3", None),
    ])  # fmt: skip
    def test_git_direct_takes_three_roles_and_warns_on_any_other(tmp_path: Path, capsys, value, kept):
        \"\"\"682 R1: `[git] direct` is unset by default and takes `admin`, `maintain` or `write`; any
        other value is a warning naming the three, and the key reads as unset. `config` shows it only
        once set.\"\"\""""
    new = """    (None, None), ('"admin"', "admin"), ('"maintain"', "maintain"), ('"write"', "write"),
        ('"none"', "none"), ('"triage"', None), ('"read"', None), ('"owner"', None), ("true", None),
        ("3", None),
    ])  # fmt: skip
    def test_git_direct_takes_three_roles_and_warns_on_any_other(tmp_path: Path, capsys, value, kept):
        \"\"\"682 R1: `[git] direct` is unset by default and takes `admin`, `maintain` or `write`, or
        (782 R1) `none`, nobody, with no warning; any other value is a warning naming them, and the
        key reads as unset. `config` shows it only once set.\"\"\""""
    assert old in s
    s = s.replace(old, new)
    old2 = """        assert len(warned) == 1 and all(r in warned[0] for r in ("admin", "maintain", "write"))"""
    new2 = """        named = ("admin", "maintain", "write", "none")
            assert len(warned) == 1 and all(r in warned[0] for r in named), warned"""
    assert old2 in s
    s = s.replace(old2, new2)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_config_resolution.py -k git_direct 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other["read"-None]
    FAILED tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other["owner"-None]
    FAILED tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other[true-None]
    FAILED tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other[3-None]
    6 failed, 4 passed, 57 deselected in 0.70s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k names_nobody 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        ) -> None:
            """782 R1: `direct = "none"` is a floor of nobody: `pr-check` and close's `--check` give it
            as the floor, not offered, with why, and read no role; an unset key's part stays null."""
            assert _pr_check(pr._repo(tmp_path / "unset"), capsys)["direct"] is None
            root = pr._repo(tmp_path, pr.PR + 'direct = "none"\n')
            pr._shipped(root)
            said = _pr_check(root, capsys)["direct"]
    >       assert said["floor"] == "none" and said["role"] is None and said["offered"] is False, said
                   ^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_land_direct_train.py:107: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_land_direct_train.py::test_a_direct_that_names_nobody_reads_no_role_and_offers_nothing
    1 failed, 36 deselected in 3.09s

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = """        # Where `land` is `pr`, the lowest GitHub role (`DIRECT_FLOORS`) close also offers `yes,
            # land it directly` (682): its `Close` pushed to the base branch, no pull request. Unset,
            # nobody. Read from the base branch, and only decides the offer: GitHub's reply to the push
            # is the authority, so the key is no boundary."""
    new = """        # Where `land` is `pr`, the lowest GitHub role (`DIRECT_FLOORS`) close also offers `yes,
            # land it directly` (682): its `Close` pushed to the base branch, no pull request. Unset,
            # or `DIRECT_NOBODY`, nobody: the latter the answer setup writes for a no (782). Read from
            # the base branch, and only decides the offer: GitHub's reply to the push is the
            # authority, so the key is no boundary."""
    assert old in s; s = s.replace(old, new)
    old = """DIRECT_FLOORS = ROLES[2:]
    """
    new = """DIRECT_FLOORS = ROLES[2:]
    # The `[git] direct` that names nobody (782 R1): setup's record of a no, read as an unset key is.
    DIRECT_NOBODY = "none"
    """
    assert old in s; s = s.replace(old, new)
    old = """            elif (section, key) == ("git", "direct"):
                    if value in DIRECT_FLOORS:
                        cfg[section][key] = value
                    else:
                        warnings.append(f"git.direct must be {', '.join(DIRECT_FLOORS[:-1])} or "
                                        f"{DIRECT_FLOORS[-1]}, got {value!s}")  # fmt: skip"""
    new = """            elif (section, key) == ("git", "direct"):
                    if value in (*DIRECT_FLOORS, DIRECT_NOBODY):
                        cfg[section][key] = value
                    else:
                        warnings.append(f"git.direct must be {', '.join(DIRECT_FLOORS)} or "
                                        f"{DIRECT_NOBODY}, got {value!s}")  # fmt: skip"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("scripts/land_change.py")
    s = p.read_text()
    old = """    floor = at["git"]["direct"]
        if floor is None:
            return None
    """
    new = """    floor = at["git"]["direct"]
        if floor is None:
            return None
        if floor == sdlc.DIRECT_NOBODY:
            return {"floor": floor, "role": None, "offered": False,
                    "why": f"[git] direct on {where} names nobody"}  # fmt: skip
    """
    assert old in s; s = s.replace(old, new)
    old = """    \"\"\"Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
        direct` unset."""
    new = """    \"\"\"Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
        direct` unset; never, and no role read, with it `none` (782 R1)."""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_land_direct_train.py -k "names_nobody or direct_alike or no_role" tests/test_config_resolution.py -k "git_direct or names_nobody or direct_alike or no_role" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    .................                                                        [100%]
    17 passed, 87 deselected in 3.94s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land_direct_train.py")
    s = p.read_text()
    old = """    said = _pr_check(root, capsys)["direct"]
        assert said["floor"] == "none" and said["role"] is None and said["offered"] is False, said"""
    new = """    said = _pr_check(root, capsys)["direct"] or {}
        assert said.get("floor") == "none" and said["role"] is None and not said["offered"], said"""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_land_direct_train.py -k names_nobody 2>&1 | grep -E "^E |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {}
    E       assert (None == 'none')
    E        +  where None = <built-in method get of dict object at 0x10a429800>('floor')
    E        +    where <built-in method get of dict object at 0x10a429800> = {}.get
    1 failed, 36 deselected in 0.67s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k git_direct 2>&1 | grep -E "^E  +assert|passed|failed" | head -4; git diff --stat
Exit: 0
Output:
    1 failed, 9 passed, 57 deselected in 0.63s
     scripts/land_change.py          |  5 ++++-
     scripts/sdlc.py                 | 11 +++++++----
     tests/test_config_resolution.py | 12 +++++++-----
     tests/test_land_direct_train.py | 16 ++++++++++++++++
     4 files changed, 34 insertions(+), 10 deletions(-)

### Call 36

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py tests/test_land_direct_train.py tests/test_direct_landing.py -n 4 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..................................................................       [100%]
    138 passed in 26.18s

### Call 37

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; cd <path-to-clone>/.claude/worktrees/782-setup-applies-pull-request-defaults && grep -n "def _config_data" -A 15 scripts/sdlc.py | head -20; grep -n "def _set_up\|def _by_name" -A 12 tests/test_readiness.py | head -40
Exit: 0
Stages: 0 0
Output:
    217-    root = _repo(tmp_path)
    218-    items = _by_name(root, capsys)
    219-    assert items["docs.product"]["status"] == "ok"
    220-    assert items["docs.product"]["detail"].startswith("off:")
    221-    assert items["retro.evidence"]["status"] == "n/a"
    222-    (root / ".sdlc").mkdir(exist_ok=True)
    --
    335:def _set_up(tmp_path: Path, capsys) -> Path:
    336-    """A repo set up as the setup eval's fixture is, its record written by this plugin."""
    337-    root = _repo(tmp_path)
    338-    shutil.copytree(ROOT / "evals" / "fixtures" / "base", root, dirs_exist_ok=True)
    339-    shutil.copytree(SET_UP, root, dirs_exist_ok=True)
    340-    assert sdlc.cmd_record(root, [], False) == 0
    341-    capsys.readouterr()
    342-    return root
    343-
    344-
    345-def test_a_set_up_repo_is_complete(tmp_path: Path, capsys) -> None:
    346-    """R1, R2: build and scan left unset, and tracked locally, are answers: setup stops."""
    347-    out = _readiness(_set_up(tmp_path, capsys), capsys)

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_readiness.py")
    s = p.read_text()
    anchor = """@pytest.mark.portable
    def test_each_task_file_is_read_once_under_the_name_the_folder_holds"""
    new = '''# ---------------------------------------------------------------- 782: the pull request defaults


    @pytest.mark.parametrize("target", ["none", "github"])
    @pytest.mark.parametrize("land", [None, "local", "pr"])
    @pytest.mark.parametrize("direct", [None, "admin", "none"])
    def test_direct_is_unchosen_only_on_github_through_pull_requests_with_no_key(
        tmp_path: Path, monkeypatch, target, land, direct
    ) -> None:
        """782 R2: `direct_unchosen()` is true for the one row of the table where the checkout's own
        file tracks on GitHub, lands through pull requests and names no `direct`, read from the file
        alone, no git and no network; a file that won't parse is false."""
        (tmp_path / ".sdlc").mkdir()
        config = tmp_path / ".sdlc" / "config.toml"
        git = "".join(f'{k} = "{v}"\\n' for k, v in (("land", land), ("direct", direct)) if v)
        text = f'[archive]\\ntarget = "{target}"\\n' + (f"[git]\\n{git}" if git else "")
        config.write_text(text, encoding="utf-8", newline="\\n")

        def run(*args, **kwargs):
            raise AssertionError(f"direct_unchosen ran {args}")

        want = (target, land, direct) == ("github", "pr", None)
        with monkeypatch.context() as m:
            m.setattr(sdlc.subprocess, "run", run)
            assert sdlc.direct_unchosen(tmp_path) is want, (target, land, direct)
            config.write_text(text + "[git\\n", encoding="utf-8", newline="\\n")
            assert sdlc.direct_unchosen(tmp_path) is False, "a file that won't parse"


    def _with_direct(root: Path, direct: str) -> None:
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8").replace("[git]\\n", f'[git]\\ndirect = "{direct}"\\n')
        config.write_text(text, encoding="utf-8", newline="\\n")


    def test_readiness_asks_for_direct_on_a_repo_landing_through_pull_requests(
        tmp_path: Path, capsys, gh
    ) -> None:
        """782 R3: with `land = "pr"` on GitHub and no `direct`, the item is `missing` and setup isn't
        complete; written, it is `ok`, naming the floor or nobody; tracked locally or landing here,
        there is none, and the `set-up` fixture stays complete."""
        root = _set_up(tmp_path, capsys)
        assert "direct" not in _items(_readiness(root, capsys)), "tracked locally"
        _on_github(root, "local")
        assert "direct" not in _items(_readiness(root, capsys)), "landing here"
        _on_github(root, "pr")
        out = _readiness(root, capsys)
        item = _by_name(root, capsys)["direct"]
        assert item["status"] == "missing" and item["detail"].startswith("not chosen"), item
        assert "auto-merge" in item["detail"] and not item["required"], item
        assert out["complete"] is False
        _with_direct(root, "admin")
        item = _by_name(root, capsys)["direct"]
        assert item["status"] == "ok" and item["detail"].startswith("admin:"), item
        text = (root / ".sdlc" / "config.toml").read_text(encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(
            text.replace('direct = "admin"', 'direct = "none"'), encoding="utf-8", newline="\\n"
        )
        item = _by_name(root, capsys)["direct"]
        assert item == {**item, "status": "ok", "detail": "none: nobody lands directly"}, item


    '''
    assert anchor in s
    s = s.replace(anchor, new + anchor)
    p.write_text(s)

    p = Path("tests/test_setup_lifecycle.py")
    s = p.read_text()
    old = """    for target, land in (("github", "local"), ("github", "pr"), ("none", None)):
            _land(repo, target, land)
            assert sdlc.setup_nudge(repo) is None, (target, land)"""
    new = """    for target, land in (("github", "local"), ("none", None)):
            _land(repo, target, land)
            assert sdlc.setup_nudge(repo) is None, (target, land)"""
    assert old in s; s = s.replace(old, new)
    anchor = """def test_a_release_that_changed_a_default_nudges_until_setup_records("""
    new = '''def test_an_unchosen_direct_keeps_the_nudge_until_one_is_written(
        repo: Path, plugin: Path, monkeypatch
    ) -> None:
        """782 R4: on GitHub with `land = "pr"` and no `direct`, an older record nudges though the
        release changed nothing, so the defaults are offered once on an update; once `direct` is
        written, `none` included, there is no nudge."""
        _land(repo, "github", "pr")
        _record(repo)
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
        assert not sdlc.drift_pending(sdlc.drift(repo))
        assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
        config = repo / ".sdlc" / "config.toml"
        for direct in ("admin", "none"):
            _land(repo, "github", "pr")
            text = config.read_text(encoding="utf-8") + f'direct = "{direct}"\\n'
            config.write_text(text, encoding="utf-8", newline="\\n")
            assert sdlc.setup_nudge(repo) is None, direct


    '''
    assert anchor in s
    s = s.replace(anchor, new + anchor)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py -k "direct or unchosen or changed_nothing" 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_readiness.py::test_direct_is_unchosen_only_on_github_through_pull_requests_with_no_key[none-pr-none]
    FAILED tests/test_readiness.py::test_direct_is_unchosen_only_on_github_through_pull_requests_with_no_key[none-pr-github]
    FAILED tests/test_readiness.py::test_readiness_asks_for_direct_on_a_repo_landing_through_pull_requests
    FAILED tests/test_setup_lifecycle.py::test_an_unchosen_direct_keeps_the_nudge_until_one_is_written
    20 failed, 3 passed, 125 deselected in 1.97s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = """def permissions_status(root: Path) -> tuple[str, str, str]:"""
    new = '''def direct_unchosen(root: Path) -> bool:
        """Whether setup still has the pull request defaults to offer here (782 R2): the checkout's own
        config parses, tracks on GitHub, writes `land = "pr"` under `[git]` and names no `direct`
        there. Read as `land_unchosen()` reads, the file alone, so the hook can afford it:
        `readiness`'s `direct` item and `setup_nudge()` both read it."""
        data, _ = _config_data(root)
        archive = (data or {}).get("archive")
        git = (data or {}).get("git")
        target = archive.get("target") if isinstance(archive, dict) else None
        git = git if isinstance(git, dict) else {}
        return target == "github" and git.get("land") == "pr" and "direct" not in git


    def permissions_status(root: Path) -> tuple[str, str, str]:'''
    assert old in s; s = s.replace(old, new, 1)
    old = """            land = cfg["git"]["land"]
                how = "through pull requests on GitHub" if land == "pr" else "on the base branch here"
                item("land", "ok", f"{land}: changes land {how}")
    """
    new = """            land = cfg["git"]["land"]
                how = "through pull requests on GitHub" if land == "pr" else "on the base branch here"
                item("land", "ok", f"{land}: changes land {how}")
            if direct_unchosen(root):
                item(
                    "direct",
                    "missing",
                    "not chosen: setup offers admins a direct landing and turns on auto-merge",
                )
            elif cfg["git"]["land"] == "pr":
                floor = cfg["git"]["direct"]
                if floor in DIRECT_FLOORS:
                    item("direct", "ok", f"{floor}: a {floor} or above is offered a direct landing")
                else:
                    item("direct", "ok", f"{DIRECT_NOBODY}: nobody lands directly")
    """
    assert old in s; s = s.replace(old, new, 1)
    old = """    setup then stops before its drafts, having read its `SKILL.md` alone. On the GitHub tracker a
        `land` item asks whether changes land through pull requests until the file answers
        (`land_unchosen()`); `setup_nudge()` shares both rules.\"\"\""""
    new = """    setup then stops before its drafts, having read its `SKILL.md` alone. On the GitHub tracker a
        `land` item asks whether changes land through pull requests until the file answers
        (`land_unchosen()`), and, landing through them, a `direct` item asks for the pull request
        defaults until the file names a `direct` (`direct_unchosen()`, 782); `setup_nudge()` shares
        every rule.\"\"\""""
    assert old in s; s = s.replace(old, new, 1)
    old = """    recorded: no record, one that won't read, or one older than the running plugin with
        `drift_pending()` or the landing question still unasked (`land_unchosen()`, 603). None when"""
    new = """    recorded: no record, one that won't read, or one older than the running plugin with
        `drift_pending()`, the landing question still unasked (`land_unchosen()`, 603) or the pull
        request defaults still unoffered (`direct_unchosen()`, 782). None when"""
    assert old in s; s = s.replace(old, new, 1)
    old = """        return line if land_unchosen(root) or drift_pending(drift(root)) else None"""
    new = """        unasked = land_unchosen(root) or direct_unchosen(root)
            return line if unasked or drift_pending(drift(root)) else None"""
    assert old in s; s = s.replace(old, new, 1)
    old = """    \"\"\"Whether `drift()` found anything setup would draft from: with `land_unchosen()`, the rule"""
    new = """    \"\"\"Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
        `direct_unchosen()`, the rule"""
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    sed -n '/^def drift_pending/,/^    return/p' scripts/sdlc.py; uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    def drift_pending(found: dict) -> bool:
        """Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
        `direct_unchosen()`, the rule
        `readiness`'s `complete` and `setup_nudge()` share, so setup never says complete while status
        sends the person to it."""
        return bool(found["breaking"] or found["refresh"] or found["report"])
    =========================== short test summary info ============================
    FAILED tests/test_readiness.py::test_readiness_asks_for_direct_on_a_repo_landing_through_pull_requests
    1 failed, 147 passed in 8.31s

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = """    \"\"\"Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
        `direct_unchosen()`, the rule
        `readiness`'s `complete` and `setup_nudge()` share, so setup never says complete while status
        sends the person to it.\"\"\""""
    new = """    \"\"\"Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
        `direct_unchosen()`, the rule `readiness`'s `complete` and `setup_nudge()` share, so setup
        never says complete while status sends the person to it.\"\"\""""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_readiness.py -k asks_for_direct 2>&1 | grep -E "^E " | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'direct'

### Call 41

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k asks_for_direct 2>&1 | grep -B5 "KeyError" | head -20; cat evals/fixtures/set-up/.sdlc/config.toml 2>/dev/null || find evals -path "*set-up*config.toml" | head
Exit: 0
Stages: 0 0
Output:
            assert "direct" not in _items(_readiness(root, capsys)), "landing here"
            _on_github(root, "pr")
            out = _readiness(root, capsys)
    >       item = _by_name(root, capsys)["direct"]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'direct'

    tests/test_readiness.py:618: KeyError
    evals/fixtures/set-up/change/.sdlc/config.toml

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_readiness.py")
    s = p.read_text()
    old = """    _on_github(root, "local")
        assert "direct" not in _items(_readiness(root, capsys)), "landing here"
        _on_github(root, "pr")
        out = _readiness(root, capsys)"""
    new = """    _on_github(root, "local")
        assert "direct" not in _items(_readiness(root, capsys)), "landing here"
        _rewrite(root, 'land = "local"', 'land = "pr"')
        out = _readiness(root, capsys)"""
    assert old in s; s = s.replace(old, new)
    old = """    text = (root / ".sdlc" / "config.toml").read_text(encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(
            text.replace('direct = "admin"', 'direct = "none"'), encoding="utf-8", newline="\\n"
        )
        item = _by_name"""
    new = """    _rewrite(root, 'direct = "admin"', 'direct = "none"')
        item = _by_name"""
    assert old in s; s = s.replace(old, new)
    old = """def _with_direct(root: Path, direct: str) -> None:
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8").replace("[git]\\n", f'[git]\\ndirect = "{direct}"\\n')
        config.write_text(text, encoding="utf-8", newline="\\n")
    """
    new = """def _rewrite(root: Path, old: str, new: str) -> None:
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8")
        assert old in text, text
        config.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\\n")


    def _with_direct(root: Path, direct: str) -> None:
        _rewrite(root, "[git]\\n", f'[git]\\ndirect = "{direct}"\\n')
    """
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    148 passed in 8.21s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py -k "direct" 2>&1 | grep -E "^FAILED|^E  +(Assertion|assert)|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('github', 'pr', 'admin')
    E           assert True is False
    E           AssertionError: ('github', 'pr', 'none')
    E           assert True is False
    E       AssertionError: {'name': 'direct', 'status': 'missing', 'detail': 'not chosen: setup offers admins a direct landing and turns on auto-merge', 'required': False}
    E       assert ('missing' == 'ok'
    E           AssertionError: admin
    E           assert 'set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup' is None

### Call 44

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "unchosen_direct" 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert None == 'set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup'
    1 failed, 85 deselected in 0.61s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "asks_for_direct" 2>&1 | grep -E "^E  +(Assertion|assert)|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'direct', 'status': 'ok', 'detail': 'not chosen: setup offers admins a direct landing and turns on auto-merge', 'required': False}
    E       assert ('ok' == 'missing'
    1 failed, 61 deselected in 0.36s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py -k "direct or unchosen or changed_nothing or complete" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    34 passed, 114 deselected in 1.75s

### Call 47

Command:
    grep -rn "ASKED\b\|ADVICE\b" tests/test_pull_request.py tests/test_land*.py tests/test_direct_landing.py tests/test_autopilot.py | grep -v "^tests/test_pull_request.py:30[89]" | head; grep -rn "\"advice\"\]" tests/*.py plugins/factory/scripts/*.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_pull_request.py:3078:ASKED = [["api", "graphql"], ["api", "repos/{owner}/{repo}/issues?state=all&per_page=1"]]
    tests/test_pull_request.py:3079:ADVICE = ["auto-merge", "squash merging off", "merge commits off", "merged branches deleted",
    tests/test_pull_request.py:3104:    assert [c[:2] for c in fake()["calls"]] == ASKED
    tests/test_pull_request.py:3329:    assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 4 + ["unknown"]
    tests/test_land_question.py:501:ONE_ASKED = (
    tests/test_land_question.py:544:    assert landing.land_question(one, "main") == ONE_ASKED
    tests/test_land_question.py:565:    assert landing.land_question(one, "main", joins=True) == ONE_ASKED, "one: no marshal"
    tests/test_pull_request.py:3088:    return code, out, {p["name"]: p for p in out["prerequisites"] + out["advice"]}
    tests/test_pull_request.py:3099:    assert [p["name"] for p in out["advice"]] == ADVICE
    tests/test_pull_request.py:3100:    assert {p["state"] for p in out["prerequisites"] + out["advice"]} == {"met"}, out
    tests/test_pull_request.py:3101:    assert not any("do" in p for p in out["prerequisites"] + out["advice"])

### Call 48

Command:
    grep -rn "advice" plugins/factory/scripts/*.py scripts/*.py skills/*/*.md plugins/factory/skills/*/*.md | grep -v "land_advice\|recommend" | head -20
Exit: 0
Stages: 0 0 0
Output:
    scripts/land_change.py:1918:    with what to do; then `advice`, what only helps. It reads the remote and GitHub, and changes
    scripts/land_change.py:1919:    nothing in either or here. Exit 1 when a prerequisite is unmet, whatever the advice says.
    scripts/land_change.py:1989:    advice = [
    scripts/land_change.py:1996:    report = {"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}
    scripts/sdlc.py:6225:    on, no advice of its own: a `deploying` one running since when (`running`, its lock held),
    scripts/sdlc.py:11604:    # In this plugin's repo, what release's question says of the skills' cases: advice, never a
    skills/release/SKILL.md:88:for them to weigh, never advice of yours), the bump and the changes that decide it (one
    skills/release/SKILL.md:116:case that fell shows as one. It is advice, never a

### Call 49

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    s = p.read_text()
    old = """# What pr-check asks GitHub: what the repo allows, then its newest issue's number (595).
    ASKED = [["api", "graphql"], ["api", "repos/{owner}/{repo}/issues?state=all&per_page=1"]]
    ADVICE = ["auto-merge", "squash merging off", "merge commits off", "merged branches deleted",
              "land_deploy"]  # fmt: skip
    """
    new = """# What pr-check asks GitHub: what the repo allows, then its newest issue's number (595), then the
    # base branch's rules and protection, for what auto-merge waits on (782 R5).
    ASKED = [["api", "graphql"], ["api", "repos/{owner}/{repo}/issues?state=all&per_page=1"],
             ["api", "repos/{owner}/{repo}/rules/branches/main"],
             ["api", "repos/{owner}/{repo}/branches/main"]]  # fmt: skip
    ADVICE = ["auto-merge", "auto-merge waits on", "squash merging off", "merge commits off",
              "merged branches deleted", "land_deploy"]  # fmt: skip
    # A ruleset that requires CI's check, so auto-merge has something to wait on.
    CHECKED = [{"type": "required_status_checks",
                "parameters": {"required_status_checks": [{"context": "check"}]}}]  # fmt: skip
    """
    assert old in s; s = s.replace(old, new)
    old = """    root = _repo(tmp_path, READY)
        before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
        code, out, _ = _pr_check(root, capsys)
        assert code == 0 and out["land"] == "local\""""
    new = """    root = _repo(tmp_path, READY)
        fake.set(land={"rules": CHECKED})
        before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
        code, out, _ = _pr_check(root, capsys)
        assert code == 0 and out["land"] == "local\""""
    assert old in s; s = s.replace(old, new)
    old = """    assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 4 + ["unknown"]
    """
    new = """    assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 5 + ["unknown"]
    """
    assert old in s; s = s.replace(old, new)
    anchor = """def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:"""
    new = '''@pytest.mark.parametrize(
        "land, state",
        [
            ({"rules": CHECKED}, "met"),
            ({"rules": [{"type": "pull_request",
                         "parameters": {"required_approving_review_count": 1}}]}, "met"),
            ({"rules": [], "branch": "protected", "reviews": "on"}, "met"),
            ({"rules": [{"type": "pull_request",
                         "parameters": {"required_approving_review_count": 0}}]}, "unmet"),
            ({"rules": [], "branch": "protected", "reviews": "off", "status_checks": "off"}, "unmet"),
            ({"rules": "fail"}, "unknown"),
            ({"rules": [], "branch": "protected", "reviews": "denied"}, "unknown"),
        ],
    )  # fmt: skip
    def test_pr_check_says_what_auto_merge_would_wait_on(
        tmp_path, fake, remote, capsys, land, state
    ) -> None:
        """782 R5: `auto-merge waits on` is `met` when the base branch requires a check or an approving
        review, by a ruleset or classic protection; `unmet` when both were read and neither is, saying
        each pull request is then merged by hand, the ruleset check that fixes it and that such a
        check can refuse an admin's direct landing; `unknown` with why otherwise. Advice: exit 0."""
        root = _repo(tmp_path, READY)
        fake.set(land=land)
        code, _, by_name = _pr_check(root, capsys)
        line = by_name["auto-merge waits on"]
        assert code == 0 and line["state"] == state, line
        if state == "met":
            assert "do" not in line, line
        elif state == "unmet":
            assert "by hand" in line["do"] and "ruleset on main" in line["do"], line
            assert "direct landing" in line["do"] and "bypass" in line["do"], line
        else:
            assert line["do"] and "by hand" not in line["do"], line


    def _writes(calls: list[list[str]]) -> list[list[str]]:
        """The calls among `calls` that would change something on GitHub."""
        verbs = {"PATCH", "POST", "PUT", "DELETE"}
        return [
            c for c in calls
            if {"-X", "--method", "--input"} & set(c) or verbs & set(c)
            or any(a.startswith("query=") and "mutation" in a for a in c)
            or c[:1] != ["api"] and c[:2] not in (["repo", "view"], ["auth", "token"])
        ]  # fmt: skip


    @pytest.mark.parametrize("setup", [False, True])
    def test_pr_check_makes_no_call_that_writes(tmp_path, fake, remote, capsys, setup) -> None:
        """782 R6: every `gh` call `pr-check`, `--setup` or not, makes is a GET or a GraphQL query,
        the tracker's `merge_requirements()` among them, on a protected branch where each of its
        reads runs."""
        root = _repo(tmp_path, READY + '[git]\\nland = "pr"\\npr_checks = ["check"]\\n')
        fake.set(land={"rules": CHECKED, "branch": "protected", "reviews": "on",
                       "status_checks": {"contexts": ["check"]}}, allows={"autoMergeAllowed": False})
        capsys.readouterr()
        sdlc.land_change.cmd_pr_check(root, setup=setup)
        calls = fake()["calls"]
        assert any("required_pull_request_reviews" in c[1] for c in calls if c[:1] == ["api"]), calls
        assert calls and not _writes(calls), _writes(calls)


    '''
    assert anchor in s; s = s.replace(anchor, new + anchor)
    p.write_text(s)

    p = Path("tests/fake_gh.py")
    s = p.read_text()
    old = """        reviews = land.get("reviews", "off")
            if reviews == "on":
                done(out=json.dumps({"required_approving_review_count": 1}))"""
    new = """        reviews = land.get("reviews", "off")
            if reviews == "on":
                done(out=json.dumps({"required_approving_review_count": 1}))
            if isinstance(reviews, dict):
                done(out=json.dumps(reviews))"""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
      ],
      "direct": null
    }
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_pr_check_on_a_repo_that_is_ready - As...
    FAILED tests/test_pull_request.py::test_pr_check_s_advice_never_fails_it - Ke...
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land0-met]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land1-met]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land2-met]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land3-unmet]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land4-unmet]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land5-unknown]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land6-unknown]
    FAILED tests/test_pull_request.py::test_pr_check_makes_no_call_that_writes[False]
    10 failed, 31 passed, 527 deselected in 8.00s

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py")
    s = p.read_text()
    start = s.index("    def required_checks(self, base: str, timeout: float) -> dict:")
    end = s.index("    def _authors(")
    new = '''    def merge_requirements(self, base: str, timeout: float) -> dict:
            """What GitHub requires before a pull request merges into `base`: `{checks, reviews, whole,
            why}`. `checks` are the required checks by name (708 R12), by a ruleset's
            `required_status_checks` rule (`ruled_checks()`) and classic protection's
            (`protected_checks()`); `reviews` the most approving reviews required (782 R5), by a
            ruleset's `pull_request` rule (`ruled_reviews()`) or classic protection's. A ruleset anyone
            who reads the repo may see; classic protection GitHub shows only to an admin. `whole` when
            every source was read, so what isn't listed isn't required; else `why`. GETs alone, each
            given `timeout` seconds."""
            repo, branch = "repos/{owner}/{repo}", quote(base, safe="")
            rules, said = self._read("api", f"{repo}/rules/branches/{branch}", timeout=timeout)
            checks, reviews = ruled_checks(rules), ruled_reviews(rules)
            why = None if isinstance(rules, list) else said or "GitHub listed no rules for the branch"
            seen, said = self._read("api", f"{repo}/branches/{branch}", timeout=timeout)
            protected = seen.get("protected") if isinstance(seen, dict) else None
            if protected is True:
                path = f"{repo}/branches/{branch}/protection"
                found, said = self._read("api", f"{path}/required_status_checks", timeout=timeout)
                if found is not None:
                    checks |= protected_checks(found)
                elif "not enabled" not in said:
                    why = why or said or "GitHub said nothing of the branch's required checks"
                found, said = self._read("api", f"{path}/required_pull_request_reviews", timeout=timeout)
                if isinstance(found, dict):
                    reviews = max(reviews, _count(found.get("required_approving_review_count")))
                elif "not enabled" not in said:
                    why = why or said or "GitHub said nothing of the branch's required reviews"
            elif protected is None:
                why = why or said or "the branch's protection couldn't be read"
            return {"checks": sorted(checks), "reviews": reviews, "whole": why is None, "why": why}

    '''
    s = s[:start] + new + s[end:]
    old = '''def protected_checks(protection: object) -> set[str]:'''
    new = '''def _count(value: object) -> int:
        """A count GitHub gave, or 0 for anything that isn't a whole number. Pure."""
        return value if isinstance(value, int) and not isinstance(value, bool) else 0


    def ruled_reviews(rules: object) -> int:
        """The most approving reviews a branch's rulesets require (782 R5): the largest
        `required_approving_review_count` of every `pull_request` rule in GitHub's list of the rules on
        a branch, 0 with none. Pure."""
        counts = [
            _count((rule.get("parameters") or {}).get("required_approving_review_count"))
            for rule in (rules if isinstance(rules, list) else [])
            if isinstance(rule, dict) and rule.get("type") == "pull_request"
        ]
        return max(counts, default=0)


    def protected_checks(protection: object) -> set[str]:'''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("scripts/land_change.py")
    s = p.read_text()
    start = s.index("def _required_line(found, trunk: str, named: list[str], unread: str | None) -> dict:")
    end = s.index("def _part_closed(")
    new = '''def _merge_requirements(found, trunk: str, unread: str | None) -> dict:
        """What GitHub requires before a pull request merges into `trunk`, through the tracker's
        `merge_requirements()`, GETs alone: read once for `_required_line()` and `_waits_line()`. A
        tracker without it, or a GitHub that can't be read (`unread`), reads as nothing whole."""
        if unread or not hasattr(found, "merge_requirements"):
            why = unread or "the tracker reads no merge requirements"
            return {"checks": [], "reviews": 0, "whole": False, "why": why}
        return found.merge_requirements(trunk, LAND_FACTS_TIMEOUT)


    def _required_line(read: dict, trunk: str, named: list[str]) -> dict:
        """`pr-check`'s `required checks` (708 R12), where the base branch names `[git] pr_checks`:
        met when GitHub requires every one before a pull request merges into `trunk`, so it never
        merges on a red one; unmet naming those it doesn't, where its rulesets and protection were
        both read; else unknown, with why. From `_merge_requirements()`'s `read`."""
        name = "required checks"
        left = [n for n in named if n not in read["checks"]]
        if not left:
            return _found(name, True, "")
        if not read["whole"]:
            return _found(name, None, f"GitHub couldn't say whether {trunk} requires "
                          f"{', '.join(left)}: {read['why']}")  # fmt: skip
        return _found(name, False, (
            f"{trunk} doesn't require {', '.join(left)}, so GitHub would merge without waiting for "
            f"{'it' if len(left) == 1 else 'them'}: require each in a ruleset on {trunk}, or unset "
            "git.pr_checks"
        ))  # fmt: skip


    def _waits_line(read: dict, trunk: str) -> dict:
        """`pr-check`'s `auto-merge waits on` (782 R5), advice: met when `trunk` requires a check or an
        approving review, which auto-merge waits on; unmet where its rulesets and protection were both
        read and require neither, so GitHub has nothing to wait on and each pull request is merged by
        hand; else unknown, with why. From `_merge_requirements()`'s `read`; it adds no rule."""
        name = "auto-merge waits on"
        if read["checks"] or read["reviews"] > 0:
            return _found(name, True, "")
        if not read["whole"]:
            return _found(name, None, f"GitHub couldn't say what {trunk} requires: {read['why']}")
        return _found(name, False, (
            f"{trunk} requires no check and no review, so auto-merge has nothing to wait on: GitHub "
            f"refuses it, and each pull request is merged by hand. Require a check, such as CI's job, "
            f"in a ruleset on {trunk}; a required check can also refuse an admin's direct landing "
            "unless the ruleset lets admins bypass it"
        ))  # fmt: skip


    '''
    s = s[:start] + new + s[end:]
    old = """    named = (sdlc._config_at(main, f"refs/heads/{trunk}") or {}) if trunk and not based else {}
        if checks := named.get("git", {}).get("pr_checks"):
            required.append(_required_line(found, trunk, checks, unread if not opens or away else None))
    """
    new = """    named = (sdlc._config_at(main, f"refs/heads/{trunk}") or {}) if trunk and not based else {}
        if trunk and not based:
            reqs = _merge_requirements(found, trunk, unread if not opens or away else None)
        else:
            reqs = {"checks": [], "reviews": 0, "whole": False, "why": based or "no base branch"}
        if checks := named.get("git", {}).get("pr_checks"):
            required.append(_required_line(reqs, trunk, checks))
    """
    assert old in s; s = s.replace(old, new, 1)
    old = """        _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
    """
    new = """        _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _waits_line(reqs, trunk),
    """
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    .........................................                                [100%]
    41 passed, 527 deselected in 7.34s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "auto_merge_would_wait" 2>&1 | grep -E "^FAILED|^E  +assert|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and 'unmet' == 'met'
    E       assert (0 == 0 and 'unmet' == 'met'
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land1-met]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land2-met]
    2 failed, 5 passed, 561 deselected in 1.21s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "auto_merge_would_wait" 2>&1 | grep -E "^FAILED|^E  +assert|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and 'unknown' == 'unmet'
    E       assert (0 == 0 and 'unknown' == 'unmet'
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land3-unmet]
    FAILED tests/test_pull_request.py::test_pr_check_says_what_auto_merge_would_wait_on[land4-unmet]
    2 failed, 5 passed, 561 deselected in 1.18s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "no_call_that_writes" 2>&1 | grep -E "^FAILED|^E  +Assert|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['api', 'repos/{owner}/{repo}/branches/main/protection/required_pull_request_reviews', '-X', 'PATCH']]
    E       AssertionError: [['api', 'repos/{owner}/{repo}/branches/main/protection/required_pull_request_reviews', '-X', 'PATCH']]
    FAILED tests/test_pull_request.py::test_pr_check_makes_no_call_that_writes[False]
    FAILED tests/test_pull_request.py::test_pr_check_makes_no_call_that_writes[True]
    2 failed, 566 deselected in 0.46s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_land_direct_train.py tests/test_direct_landing.py tests/test_land_pr.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    Command did not complete within its 420s timeout and was moved to the background (ID: bei3dmb9j). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-d

### Call 55

Command:
    grep -n '@command("pr-check"' -A 12 scripts/sdlc.py; grep -n "^READ_ONLY\|^ALLOW_RULES\|^def command\b\|^def command(" scripts/sdlc.py; grep -n "pr-check" docs/FEATURES.md docs/REFERENCE.md | head -20
Exit: 0
Stages: 0 0
Output:
    108:def command(name: str, about: str, *specs: tuple):
    16114:READ_ONLY = (
    16119:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]
    docs/FEATURES.md:60:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under th
    docs/REFERENCE.md:538:landed, from its `Sdlc-Base:`; the review wait leaves it out. `sdlc.py pr-check` says the same offer
    docs/REFERENCE.md:540:changes neither pr-check's prerequisites nor its exit.
    docs/REFERENCE.md:547:`land-check` and `train --begin` run `sdlc.py pr-check` first and refuse while a prerequisite isn't
    docs/REFERENCE.md:550:before pr-check, so the train begins on the pulled tip and the pull is never a counted move. A
    docs/REFERENCE.md:551:base the pull leaves as it is (ahead, diverged, a dirty main checkout) is refused by pr-check, the
    docs/REFERENCE.md:556:- **Before each proposal,** `pr-check` runs again. A base branch the remote moved stops the train
    docs/REFERENCE.md:588:- **pr-check's `required checks`** is `met` only when GitHub requires every named check before a
    docs/REFERENCE.md:631:landing here, a question that didn't offer it for every change named, and an offer pr-check no
    docs/REFERENCE.md:687:whether changes land through pull requests. With it, the facts `sdlc.py pr-check --setup` reads
    docs/REFERENCE.md:691:"local"` included, so it is never asked again. A `pr` that `pr-check` refuses writes nothing, and
    docs/REFERENCE.md:694:a `pr` puts the register on issues from the start. `sdlc.py pr-check` itself changes nothing and

### Call 56

Command:
    sed -n 100,135p scripts/sdlc.py; grep -n '"pr-check"' scripts/*.py | head; sed -n 1,60p tests/test_feature_map.py | head -80
Exit: 0
Stages: 0 0
Output:
        "scripts/closing.py",
        "scripts/land_change.py",
        "scripts/land_record.py",
    )
    COLUMN_RE = re.compile(r'\{ key: "[a-z-]+", label: "([^"]+)"')
    CHANGE_RE = re.compile(r"\b\d{3}-[a-z]")


    def _text(path: Path) -> str:
        return path.read_text(encoding="utf-8")


    def _entries() -> dict[str, str]:
        """Each entry's term and the rest of its line."""
        found = {}
        for line in _text(FEATURES).splitlines():
            m = ENTRY_RE.match(line)
            if m:
                assert m[1] not in found, f"{m[1]} has two entries"
                found[m[1]] = m[2]

### Call 57

Command:
    grep -n "COMMANDS\|command" tests/test_feature_map.py | head -20; sed -n 136,150p scripts/sdlc.py; sed -n 6390,6410p scripts/sdlc.py
Exit: 0
Output:
        "remove its entry from the deploy record, so the next close goes ahead; refused while it "
        "runs; runs nothing",
        arg("id", help="the change, e.g. 023"),
    )
    def cli_deployed(root: Path, home: Path, args) -> int:
        return cmd_deployed(root, args.id)


    @command(
        "pr-check",
        'what this repo needs before [git] land = "pr", each met, unmet or unknown with what to do; '
        "reads the remote and GitHub and changes nothing; exit 1 when one is unmet",
        arg(
            "--setup",
            action="store_true",
            help="also the facts setup's landing question shows, and its recommendation; with no "
            "config, judged against what a first setup would write",
        ),
    )
    def cli_pr_check(root: Path, home: Path, args) -> int:

### Call 58

Command:
    grep -n "def test" tests/test_feature_map.py | head -40; grep -n "surface\|COMMANDS" tests/test_feature_map.py | head
Exit: 0
Stages: 1 0
Output:
    85:def test_every_fixed_term_has_an_entry() -> None:
    95:def test_the_feature_map_points_at_real_things() -> None:
    116:def test_every_overlap_marker_parses() -> None:
    141:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    157:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    172:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    181:def test_every_vocabulary_term_has_an_entry() -> None:
    315:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    350:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    373:def test_agents_md_fits_100_columns() -> None:
    384:def test_agents_md_architecture_stays_a_map() -> None:
    422:def test_docs_spell_each_constant_as_the_code_does() -> None:
    443:def test_tell_and_amend_are_on_both_maps() -> None:
    454:def test_instruct_is_on_both_maps() -> None:

### Call 59

Command:
    sed -n 60,115p tests/test_feature_map.py; sed -n 181,215p tests/test_feature_map.py
Exit: 0
Output:
        (r"\bapproval gates?\b", "approval"),
        (r"\bgates? at (a|the|every|each) (WAIT|stage)\b", "approval"),
        (r"\bgated (skill|span)s?\b", "a skill with a WAIT, the WAIT's span"),
        (r"\bslower (check|gate)\b", "slow gate"),
        (r"\baccepted as shown\b", "approved"),
        (r"\byes accepts\b", "approved"),
        (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
        (r"\bartifacts under work/", "artifacts under .sdlc/work/"),
    )
    # A name the code no longer answers to, matched in code and prose alike.
    RETIRED_NAMES = (
        r"sdlc\.py['\"]?\s+check\b",
        r"`check --strict`",
        r"sdlc-factory:verifier",
        r"\bland-verify\b",
        r"--task verify\b",
        r"agents/verifier\.md",
        r"prompts/(land-)?verify\.md",
        # 517: the factory's spec skill, retired; its spec-writer agent keeps its name.
        r"sdlc-factory:spec(?![\w-])",

### Call 60

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/bei3dmb9j.output | tail -5
Exit: 0
Stages: 0 0
Output:
    (Bash completed with no output)

### Call 61

Command:
    sed -n 440,475p tests/test_feature_map.py; grep -n "^VOCABULARY" -A 12 tests/test_feature_map.py; grep -n "^- \*\*\`" docs/FEATURES.md | grep -i "land\|pull\|direct\|setup" | head
Exit: 0
Stages: 0 0 0
Output:
    171-
    172-def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    173-    """227 R12.4: each of ship's passes (`PASS_NAMES`) has its `ship-<name>` entry, and the docs
    174-    review's list key `docs.reviewed` one too."""
    175-    entries = _entries()
    176-    assert [n for n in sdlc.PASS_NAMES if f"ship-{n}" not in entries] == []
    177-    assert "`sdlc:docs`" in entries["ship-docs"]
    178-    assert "docs.reviewed" in entries and "reviewed" in sdlc.CONFIG_KEYS["docs"]
    179-
    180-
    58:- **`skills' cases`**: a host's own paid eval suite for its skills, `[cases]` `scope` and `run`: scored, scoped by the diff (`scope`, offline and free, picks the cases and a cap in dollars), asked before each run, its cap shown and never
    59:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read into what it pri
    60:- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under the team's rules, a
    61:- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull request it waits
    63:- **`approval`**: a person's yes at a WAIT, the only thing that lets a writing skill write; never a gate, which runs a command. A factory landing's WAIT approves itself only on a batch with no risk signal. Specified: `guide/process.md`.
    64:- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a perso
    65:- **`precheck`**: the factory build's step that clears a change's acceptance checks before it is handed back to `stage: test`, running them only when every command is on the read-only list and holding them otherwise, so the landing's que
    69:- **`validation`**: did we build the right thing: the milestones and the product's outcomes, which the retro judges. Never a check of the code. Specified: `guide/process.md`. Depends on: `retro`, `direction`, `outcome`.
    74:- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. S
    76:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md` in the main che

### Call 62

Command:
    grep -n "^def _rule\|^def _frontmatter\|^def _allowed\|^SKILLS\|^def _skill\|allowed-tools\|^def _front" tests/test_skills.py | head -15; grep -n "def test_only_the_named_steps_push" tests/test_skills.py
Exit: 0
Output:
    25:SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted(
    46:def _skill_text(skill: Path) -> str:
    267:    assert post.get("allowed-tools"), "a read-only skill that can Write is not read-only"
    321:    assert "AskUserQuestion" in frontmatter.load(BY_ID[name])["allowed-tools"], name
    519:    assert set(skill["allowed-tools"]) == {
    648:        assert "EnterPlanMode" in skill["allowed-tools"], name
    714:    assert not [t for t in skill["allowed-tools"] if "factory" in t]
    720:    assert "EnterWorktree" in intent["allowed-tools"] and "EnterWorktree" in intent.content
    721:    assert "ExitWorktree" in close["allowed-tools"]
    737:        for t in close["allowed-tools"]
    762:    assert "Edit" not in close["allowed-tools"]
    1306:    assert frontmatter.load(skill)["allowed-tools"] == [
    1545:    tools = frontmatter.load(ROOT / "skills" / name / "SKILL.md")["allowed-tools"]
    1574:    assert frontmatter.load(BY_ID["sdlc:idea"])["allowed-tools"] == [
    1592:    assert post["allowed-tools"] == [
    1057:def test_only_the_named_steps_push() -> None:

### Call 63

Command:
    sed -n 1,60p tests/test_skills.py; sed -n 1535,1560p tests/test_skills.py; tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/bei3dmb9j.output
Exit: 0
Output:
    @pytest.mark.parametrize("name", ["idea", "bug"])
    def test_filing_an_entry_needs_no_edit_tool(name: str) -> None:
        """553 R17: `/sdlc:idea` and `/sdlc:bug` change no file in place, so neither is given `Edit`."""
        tools = frontmatter.load(ROOT / "skills" / name / "SKILL.md")["allowed-tools"]
        assert "Edit" not in tools and "Write" in tools


    @pytest.mark.parametrize("name", [*FILES_THROUGH_THE_SCRIPT, "intent"])
    def test_the_register_is_read_through_the_script(name: str) -> None:
        """553 R18: each reads the main checkout's entries with `sdlc.py entries`, before its WAIT."""
        skill = ROOT / "skills" / name / "SKILL.md"
        run = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py entries'
        assert f"Bash({run} *)" in _bash_rules(skill)
        before = re.split(r"^## Step \d+ — WAIT.*$", frontmatter.load(skill).content, flags=re.M)[0]
        assert any(c.startswith(run) for c in _block_commands(before)), name


    @pytest.mark.parametrize("name", FILES_THROUGH_THE_SCRIPT)
    def test_the_edit_file_is_written_only_after_the_yes(name: str) -> None:

### Call 64

Command:
    grep -n "^sdlc = \|^def _load\|^def _bash_rules" tests/test_skills.py
Exit: 0
Output:
    79:def _load():
    86:sdlc = _load()
    1977:def _bash_rules(skill: Path) -> list[str]:

### Call 65

Command:
    tail -3 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/bei3dmb9j.output
Exit: 0
Output:
    710 passed, 1 skipped in 548.28s (0:09:08)

    [exited with code 0]

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    s = p.read_text()
    anchor = """def test_pr_check_s_base_branch_the_remote_lacks(tmp_path, fake, capsys) -> None:"""
    new = '''OFFER = 'and turn on "Allow auto-merge" in the repo\\'s settings on GitHub'


    def _role_reads(fake) -> list[list[str]]:
        return fake.ran("repo", "view", "--json", "viewerPermission")


    @pytest.mark.parametrize(
        "allowed, role, offered",
        [(True, "ADMIN", False), (False, "ADMIN", True), (False, "MAINTAIN", False),
         (False, "fail", False)],
    )  # fmt: skip
    def test_pr_check_for_setup_says_what_a_pr_answer_brings(
        tmp_path, fake, remote, capsys, allowed, role, offered
    ) -> None:
        """782 R7: `--setup` adds `pr_defaults`, `direct` admin and what auto-merge needs: the role
        read once; the clause setup's question carries only where the setting is off and the account
        is an admin; otherwise none, and, while the setting is off, what to turn on, where, and that
        an admin can. A plain `pr-check` reads no role and has no such part."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": allowed}, role=role)
        capsys.readouterr()
        sdlc.land_change.cmd_pr_check(root)
        assert "pr_defaults" not in json.loads(capsys.readouterr().out) and not _role_reads(fake)
        _, out, _ = _for_setup(root, capsys)
        said = out["pr_defaults"]
        assert said["direct"] == "admin" and len(_role_reads(fake)) == 1, said
        auto = said["auto_merge"]
        assert auto["allowed"] is allowed and auto["offer"] == (OFFER if offered else None), auto
        assert auto["role"] == (None if role == "fail" else role.lower()), auto
        if allowed or offered:
            assert auto["do"] is None, auto
        else:
            assert "Allow auto-merge" in auto["do"] and "settings on GitHub" in auto["do"], auto
            assert "admin" in auto["do"], auto


    def test_a_first_setup_is_offered_auto_merge_on_the_tracker_it_assumes(
        tmp_path, fake, remote, capsys
    ) -> None:
        """782 R7: with no config, the GitHub tracker setup would write is assumed for the offer too;
        a repo tracked locally is offered nothing and reads no role."""
        root = _repo(tmp_path, READY)
        _git(root, "rm", "-q", ".sdlc/config.toml")
        _git(root, "commit", "-q", "-m", "Not set up")
        fake.set(allows={"autoMergeAllowed": False})
        _, out, _ = _for_setup(root, capsys)
        assert out["pr_defaults"]["auto_merge"]["offer"] == OFFER, out["pr_defaults"]
        local = _repo(tmp_path / "local", '[archive]\\ntarget = "none"\\n')
        before = len(_role_reads(fake))
        _, out, _ = _for_setup(local, capsys)
        auto = out["pr_defaults"]["auto_merge"]
        assert auto["offer"] is None and auto["role"] is None and auto["do"], auto
        assert len(_role_reads(fake)) == before


    def _allow(root: Path, capsys) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.cmd_allow_auto_merge(root)
        return code, json.loads(capsys.readouterr().out)


    PATCH = ["api", "-X", "PATCH", "repos/{owner}/{repo}", "-F", "allow_auto_merge=true"]


    def _patches(fake) -> list[list[str]]:
        return [c for c in fake()["calls"] if "PATCH" in c or "-X" in c or "--method" in c]


    def test_allow_auto_merge_turns_the_setting_on_with_one_call(tmp_path, fake, remote, capsys):
        """782 R8: off, with an admin's account, one PATCH through the tracker, then the setting read
        back: `on` is what the re-read says."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": False})
        code, out = _allow(root, capsys)
        assert code == 0 and out["changed"] is True and out["on"] is True, out
        assert _patches(fake) == [PATCH], _patches(fake)
        calls = [c[:2] for c in fake()["calls"]]
        assert calls[calls.index(PATCH[:2]) + 1 :].count(["api", "graphql"]) == 1, "read back"
        assert "allow-auto-merge" in sdlc.COMMANDS


    def test_allow_auto_merge_already_on_writes_nothing(tmp_path, fake, remote, capsys) -> None:
        """782 R8: allowed already, exit 0, `changed` false, no write."""
        code, out = _allow(_repo(tmp_path, READY), capsys)
        assert code == 0 and out["changed"] is False and out["on"] is True, out
        assert not _patches(fake)


    @pytest.mark.parametrize("case", ["local", "unread", "maintain", "refused", "ignored"])
    def test_allow_auto_merge_refuses(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
        """782 R8: exit 1 off the GitHub tracker, where GitHub can't be read, or below admin, naming
        the setting and where, each with no write; with GitHub's words where it refuses the one write;
        and where the re-read still says off."""
        root = _repo(tmp_path, '[archive]\\ntarget = "none"\\n' if case == "local" else READY)
        fake.set(allows={"autoMergeAllowed": False}, role="MAINTAIN" if case == "maintain" else "ADMIN",
                 patch=case if case in ("refused", "ignored") else None)  # fmt: skip
        if case == "unread":
            monkeypatch.setenv("FAKE_GH_FAIL", "all")
        code, out = _allow(root, capsys)
        assert code == 1 and out["why"], out
        if case in ("refused", "ignored"):
            assert _patches(fake) == [PATCH] and out["on"] is False, out
        else:
            assert not _patches(fake), _patches(fake)
        said = {"local": "github", "unread": "boom", "maintain": "Allow auto-merge",
                "refused": "Must have admin rights", "ignored": "off"}[case]  # fmt: skip
        assert said in out["why"], out
        if case == "maintain":
            assert "settings on GitHub" in out["why"] and "maintain" in out["why"], out


    '''
    assert anchor in s; s = s.replace(anchor, new + anchor)
    p.write_text(s)

    p = Path("tests/fake_gh.py")
    s = p.read_text()
    old = """    asked = next((a for a in args if a.split("?")[0].endswith("/reviews")), None)"""
    new = """    if args[:4] == ["api", "-X", "PATCH", "repos/{owner}/{repo}"]:
            # A repo setting changed (782 R8): `patch` in the state `refused` as GitHub refuses one
            # below admin, `ignored` taken and not applied; else each `-F key=true` set.
            if st.get("patch") == "refused":
                warn("gh: Must have admin rights to Repository. (HTTP 403)")
                done(1)
            if st.get("patch") != "ignored" and "allow_auto_merge=true" in args:
                st.setdefault("allows", {})["autoMergeAllowed"] = True
            done(out=json.dumps({"allow_auto_merge": st.get("allows", {}).get("autoMergeAllowed")}))
        asked = next((a for a in args if a.split("?")[0].endswith("/reviews")), None)"""
    assert old in s; p.write_text(s.replace(old, new))

    p = Path("tests/test_skills.py")
    s = p.read_text()
    anchor = """def test_only_the_named_steps_push() -> None:"""
    new = '''# What may never run `allow-auto-merge` (782 R9): every skill but setup, the hook, close, the
    # landings, the update check and the factory's scripts.
    NO_AUTO_MERGE = [
        *(s for s in SKILLS if _id(s) != "sdlc:setup"),
        ROOT / "hooks" / "hooks.json",
        ROOT / "scripts" / "closing.py",
        *sorted((ROOT / "scripts").glob("land_*.py")),
        ROOT / "scripts" / "updates.py",
        *sorted((FACTORY / "scripts").rglob("*.py")),
    ]


    def test_only_setup_turns_auto_merge_on() -> None:
        """782 R9: `allow-auto-merge` writes on GitHub, so it is in neither `READ_ONLY` nor
        `ALLOW_RULES`; setup alone holds its rule, as it runs it, and nothing else names the command or
        the tracker's `allow_auto_merge()`."""
        name = "allow-auto-merge"
        assert name in sdlc.COMMANDS and name not in sdlc.READ_ONLY
        assert not [r for r in sdlc.ALLOW_RULES if name in r]
        rule = f'Bash(uv run --quiet --script "${{CLAUDE_PLUGIN_ROOT}}"/scripts/sdlc.py {name} *)'
        assert rule in _bash_rules(BY_ID["sdlc:setup"])
        files = [*NO_AUTO_MERGE, *(p for s in SKILLS if _id(s) != "sdlc:setup" for p in _side_files(s))]
        callers = [
            p.relative_to(ROOT).as_posix()
            for p in files
            if re.search(r"allow-auto-merge|allow_auto_merge\\(", p.read_text(encoding="utf-8"))
        ]
        assert callers == [], callers
        assert len(files) > len(SKILLS) and (FACTORY / "scripts" / "factory.py") in files


    '''
    assert anchor in s; s = s.replace(anchor, new + anchor)
    p.write_text(s)

    p = Path("tests/test_feature_map.py")
    s = p.read_text()
    s = s.rstrip("\n") + '''


    def test_allow_auto_merge_is_on_the_feature_map() -> None:
        """782 R12: the one command that changes a setting on GitHub has its entry."""
        entries = _entries()
        assert "allow-auto-merge" in entries
        assert "/sdlc:setup" in entries["allow-auto-merge"]
    '''
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_answer_brings or first_setup_is_offered or allow_auto_merge" tests/test_skills.py tests/test_feature_map.py 2>&1 | grep -E "FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_pull_request.py::test_pr_check_for_setup_says_what_a_pr_answer_brings[True-ADMIN-False]
    FAILED tests/test_pull_request.py::test_pr_check_for_setup_says_what_a_pr_answer_brings[False-ADMIN-True]
    FAILED tests/test_pull_request.py::test_pr_check_for_setup_says_what_a_pr_answer_brings[False-MAINTAIN-False]
    FAILED tests/test_pull_request.py::test_pr_check_for_setup_says_what_a_pr_answer_brings[False-fail-False]
    FAILED tests/test_pull_request.py::test_a_first_setup_is_offered_auto_merge_on_the_tracker_it_assumes
    FAILED tests/test_pull_request.py::test_allow_auto_merge_turns_the_setting_on_with_one_call
    FAILED tests/test_pull_request.py::test_allow_auto_merge_already_on_writes_nothing
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[local] - Att...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[unread] - At...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[maintain] - ...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[refused] - A...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[ignored] - A...
    FAILED tests/test_feature_map.py::test_allow_auto_merge_is_on_the_feature_map
    13 failed, 1352 deselected in 3.79s

### Call 67

Command:
    grep -n "^def _emit\|^def emit\|^def _json_out\|def _print_json" scripts/sdlc.py scripts/closing.py | head; sed -n '/^def cli_pr_check/,/^$/p' scripts/sdlc.py; grep -n "print(json.dumps(out, indent=2))" scripts/sdlc.py | head -3
Exit: 0
Stages: 1 0
Output:
    scripts/closing.py:1589:def _emit(report: dict, code: int) -> int:
    def cli_pr_check(root: Path, home: Path, args) -> int:
        return land_change.cmd_pr_check(root, setup=args.setup)

### Call 68

Command:
    sed -n 1589,1600p scripts/closing.py; grep -n "json.dumps(out" scripts/sdlc.py | head -5; grep -n "^def cmd_readiness" scripts/sdlc.py; grep -n "^ALLOWS\b\|^ALLOWS =\|^ALLOWS_QUERY" -A 6 scripts/trackers/github.py
Exit: 0
Output:
        """The change close was asked for, in a `_Close` with the report begun; its `branch` is
        empty when no change was named or the name matches no worktree, or several, which the
    1166:    print(json.dumps(out, indent=2, ensure_ascii=False))
    4537:    print(json.dumps(out, indent=2, ensure_ascii=False))
    4700:    print(json.dumps(out, indent=2, ensure_ascii=False))
    6580:    print(json.dumps(out, indent=2, ensure_ascii=False))
    7311:    print(json.dumps(out, indent=2, ensure_ascii=False))
    16253:def cmd_readiness(root: Path) -> int:
    112:ALLOWS = {
    113-    "rebase": "rebaseMergeAllowed", "squash": "squashMergeAllowed",
    114-    "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
    115-    "delete_branch": "deleteBranchOnMerge",
    116-}  # fmt: skip
    117:ALLOWS_QUERY = (
    118-    "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
    119-    + " ".join(ALLOWS.values())
    120-    + " } }"
    121-)
    122-# Auto-merge by rebase, asked for by the mutation and never by `gh`'s own merge command, which
    123-# merges at once a pull request nothing blocks. The mutation refuses such a one instead, and one

### Call 69

Command:
    grep -rn "PATCH\|\"-X\"" tests/*.py scripts/trackers/*.py | grep -v "^tests/test_pull_request.py\|fake_gh" | head; grep -n "^def cmd_setup_commit\|^@command(\"setup-commit\"" scripts/sdlc.py
Exit: 0
Output:
    tests/test_autopilot.py:1353:    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    tests/test_autopilot.py:1361:    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    tests/test_autopilot.py:1362:    for task in factory.PATCH_TASKS:
    tests/test_autopilot.py:1365:        assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], (task, out)
    tests/test_autopilot.py:1367:    assert code == 1 and out["refusals"] == [factory.NO_PATCH_AUTOPILOT], out
    tests/test_autopilot.py:1376:    assert not tasks & set(factory.PATCH_TASKS), tasks
    tests/test_checkout.py:399:    subprocess.run(["git", "-C", str(made), "rebase", "-q", "-X", "theirs", "main"], check=True)
    tests/test_board.py:727:    for method in ("POST", "PUT", "DELETE", "PATCH"):
    tests/test_board.py:5415:    for method in ("POST", "PUT", "DELETE", "PATCH"):
    tests/test_board.py:7762:    patch = {**ROUND_ONE, "state": "done", "why": None, "builds": PATCH_BUILDS}
    16690:def cmd_setup_commit(

### Call 70

Command:
    grep -n '^@command(\s*$' scripts/sdlc.py | awk -F: '$1>16600 && $1<16700' ; sed -n '/^def cmd_setup_commit(/,+3p' scripts/sdlc.py; grep -n '"setup-commit",' scripts/sdlc.py
Exit: 0
Output:
    16634:@command(
    def cmd_setup_commit(
        root: Path, paths: list[str], check_only: bool = False, approved: str | None = None
    ) -> int:
        """Commit what setup wrote, behind its one yes (436): one commit, on the base branch in the
    144:    "readiness", "drift", "record", "setup-commit", "reset", "update",
    16780:    "setup-commit",

### Call 71

Command:
    sed -n 16775,16810p scripts/sdlc.py
Exit: 0
Output:
        default: list[tuple[str, str]], host: list[tuple[str, str]], base: dict[str, str] | None
    ) -> list[dict]:
        """Each block of a host doc against its default, by key: what the plugin changed (`added`,
        `refreshed`, `removed`), what the host did (`own`, `edited`, `host-removed`), both (`conflict`),
        or neither (`current`). With no base, only `current`, `added`, `own` and `differs`."""
        d, h = dict(default), dict(host)
        out = []
        for key in dict.fromkeys([k for k, _ in default] + [k for k, _ in host]):
            dt, ht = d.get(key), h.get(key)
            dh, hh = (unit_hash(t) if t is not None else None for t in (dt, ht))
            bh = base.get(key) if base is not None else None
            if dt is not None and ht is not None:
                if dh == hh:
                    cls = "current"
                elif base is None:
                    cls = "differs"
                elif bh == hh:
                    cls = "refreshed"
                elif bh == dh:
                    cls = "edited"

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = """def cli_setup_commit(root: Path, home: Path, args) -> int:
        return cmd_setup_commit(root, args.paths, args.check, args.approved)

    """
    new = '''def cli_setup_commit(root: Path, home: Path, args) -> int:
        return cmd_setup_commit(root, args.paths, args.check, args.approved)


    AUTO_MERGE_TIMEOUT = 15.0  # seconds each of `allow-auto-merge`'s calls to GitHub may take
    # Where a person turns the setting on by hand, which every refusal names.
    AUTO_MERGE_WHERE = (
        'turn on "Allow auto-merge" in the repo\\'s settings on GitHub (Settings, General, Pull '
        "Requests)"
    )


    def cmd_allow_auto_merge(root: Path) -> int:
        """Turn on GitHub's "Allow auto-merge" for this repo (782 R8), the one setting on GitHub the
        plugin changes, run by setup's Step 5 alone, after a yes whose question named it. Refused,
        exit 1 with no write, off the GitHub tracker, where GitHub can't be read or for an account
        below admin, each naming where a person turns it on. Already on, exit 0, `changed` false.
        Otherwise one write, through the tracker's `allow_auto_merge()`, and the setting read back:
        `on` is what GitHub then says, and exit 1 unless it is on. Writes nothing here."""
        home = main_root(root)
        cfg = load_config(home)[0]

        def said(code: int, on: bool | None, why: str | None, changed: bool = False) -> int:
            print(json.dumps({"changed": changed, "on": on, "why": why}, indent=2))
            return code

        target = cfg["archive"]["target"]
        if target != "github":
            return said(1, None, f'archive.target is {target!r}, not "github": no repo on GitHub to '
                        "change")  # fmt: skip
        found = tracker(home, cfg)
        allows = {} if (away := found.unavailable()) else found.proposal(None)
        if allows.get("auto_merge") is None:
            why = away or allows.get("why") or "GitHub didn't say what the repo allows"
            return said(1, None, f"GitHub can't be read: {why}. Nothing was changed; {AUTO_MERGE_WHERE}")
        if allows["auto_merge"]:
            return said(0, True, None)
        read = found.permission(AUTO_MERGE_TIMEOUT)
        if read["role"] != "admin":
            who = (f"the account's role on the repo is {read['role']}" if read["role"]
                   else f"the account's role on the repo couldn't be read: {read['why']}")  # fmt: skip
            return said(1, False, f"{who}, and only an admin may change the setting: an admin can "
                        f"{AUTO_MERGE_WHERE}")  # fmt: skip
        made = found.allow_auto_merge(AUTO_MERGE_TIMEOUT)
        if made["why"]:
            return said(1, False, f"GitHub refused it: {made['why']}")
        on = found.proposal(None).get("auto_merge")
        if on is not True:
            return said(1, on, f"GitHub took the change, but says auto-merge is "
                        f"{'off' if on is False else 'unknown'}: {AUTO_MERGE_WHERE}")  # fmt: skip
        return said(0, True, None, changed=True)


    @command(
        "allow-auto-merge",
        'turn on GitHub\\'s "Allow auto-merge" for this repo, after setup\\'s yes named it: refused '
        "off the GitHub tracker or below admin; changes that one setting and nothing here",
    )
    def cli_allow_auto_merge(root: Path, home: Path, args) -> int:
        return cmd_allow_auto_merge(root)

    '''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("scripts/trackers/github.py")
    s = p.read_text()
    old = """    def _requires_pr(
            self, repo: str, branch: str, protected: bool | None, timeout: float"""
    new = '''    def allow_auto_merge(self, timeout: float) -> dict:
            """Turn on the repo's "Allow auto-merge" (782 R8): `{why}`, None when GitHub took it,
            else its words, from one `gh api -X PATCH` given `timeout` seconds. The one call here
            that changes a repo's settings, made only by `sdlc.py allow-auto-merge`."""
            try:
                out = self._gh(
                    "api", "-X", "PATCH", "repos/{owner}/{repo}", "-F", "allow_auto_merge=true",
                    timeout=timeout,
                )  # fmt: skip
            except subprocess.TimeoutExpired:
                return {"why": f"gh api timed out after {timeout:.0f}s"}
            except OSError as e:
                return {"why": f"gh api failed: {e}"}
            if out.returncode:
                return {"why": out.stderr.strip() or f"gh api exited {out.returncode}"}
            return {"why": None}

        def _requires_pr(
            self, repo: str, branch: str, protected: bool | None, timeout: float'''
    assert old in s; s = s.replace(old, new, 1)
    old = """base branch requires pull requests, who owns the repo and who commits to it (`land_facts()`),
    and, for close's direct landing (682), the signed-in account's role on the repo (`permission()`),
    reads alone. It never"""
    new = """base branch requires pull requests, who owns the repo and who commits to it (`land_facts()`),
    and, for close's direct landing (682), the signed-in account's role on the repo (`permission()`),
    reads alone; and, for setup alone, turns on the repo's "Allow auto-merge" (`allow_auto_merge()`,
    782), the one repo setting it changes. It never"""
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)

    p = Path("scripts/land_change.py")
    s = p.read_text()
    old = """def cmd_pr_check(root: Path, setup: bool = False) -> int:"""
    new = '''# What a `pr` answer at setup brings (782 R7): the `[git] direct` it writes, and the clause setup's
    # question carries where it would turn auto-merge on.
    PR_DEFAULT_DIRECT = "admin"
    AUTO_MERGE_OFFER = 'and turn on "Allow auto-merge" in the repo\\'s settings on GitHub'


    def _pr_defaults(found, allows: dict, github: bool) -> dict:
        """`pr-check --setup`'s `pr_defaults` (782 R7): the `direct` a `pr` answer writes, and
        `auto_merge`, `{allowed, role, offer, do}`. The role is read once, through the tracker's
        `permission()`, on GitHub's tracker (`github`, assumed so on a first setup) where it can run;
        `offer`, the clause for setup's question, only with the setting off and an admin's account;
        else, with the setting not on, `do`: what to turn on, where, and that an admin can."""
        allowed = allows.get("auto_merge")
        role = None
        if github and hasattr(found, "permission") and not found.unavailable():
            read = found.permission(ROLE_TIMEOUT)
            role = read["role"] if read["role"] in sdlc.ROLES else None
        offer = AUTO_MERGE_OFFER if allowed is False and github and role == "admin" else None
        do = None
        if allowed is not True and offer is None:
            who = f"this account is {role}" if role else "this account's role couldn't be read"
            do = (f"{sdlc.AUTO_MERGE_WHERE}, so close's pull requests merge once they may: an admin "
                  f"of the repo can, and {who}")  # fmt: skip
        auto = {"allowed": allowed, "role": role, "offer": offer, "do": do}
        return {"direct": PR_DEFAULT_DIRECT, "auto_merge": auto}


    def cmd_pr_check(root: Path, setup: bool = False) -> int:'''
    assert old in s; s = s.replace(old, new, 1)
    old = """        report |= {"facts": facts, "recommend": recommend, "recommend_why": because,
                       "assumed": assumed}  # fmt: skip"""
    new = """        report |= {"facts": facts, "recommend": recommend, "recommend_why": because,
                       "assumed": assumed,
                       "pr_defaults": _pr_defaults(found, allows, target == "github")}  # fmt: skip"""
    assert old in s; s = s.replace(old, new, 1)
    old = """    With `setup`, the evidence for setup's landing question as well (603 R5): `facts`
        (`_land_facts()`), `recommend` and `recommend_why` (`land_advice()`), and `assumed`. With no"""
    new = """    With `setup`, the evidence for setup's landing question as well (603 R5): `facts`
        (`_land_facts()`), `recommend` and `recommend_why` (`land_advice()`), `assumed`, and what a
        `pr` answer brings (`_pr_defaults()`, 782 R7), the one part that reads the role. With no"""
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_answer_brings or first_setup_is_offered or allow_auto_merge" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    12 passed, 568 deselected in 2.19s

### Call 73

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_answer_brings" 2>&1 | grep -E "^E  +Assert|FAILED|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'allowed': False, 'role': 'maintain', 'offer': 'and turn on "Allow auto-merge" in the repo\'s settings on GitHub', 'do': None}
    FAILED tests/test_pull_request.py::test_pr_check_for_setup_says_what_a_pr_answer_brings[False-MAINTAIN-False]
    1 failed, 3 passed, 576 deselected in 1.29s

### Call 74

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge" 2>&1 | grep -E "^E  +Assert|FAILED|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'changed': True, 'on': True, 'why': None}
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[maintain] - ...
    1 failed, 6 passed, 573 deselected in 3.55s

### Call 75

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge" 2>&1 | grep -E "^E  +Assert|FAILED|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: read back
    E       AssertionError: {'changed': True, 'on': True, 'why': None}
    FAILED tests/test_pull_request.py::test_allow_auto_merge_turns_the_setting_on_with_one_call
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[ignored] - A...
    2 failed, 5 passed, 573 deselected in 0.89s

### Call 76

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge or pr_answer or first_setup or pr_check" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    53 passed, 527 deselected in 9.11s

### Call 77

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/drafts.md")
    s = p.read_text()
    old = """`capped`. Propose `recommend`, with `recommend_why`; when it is null, propose no answer and say
    `no recommendation: <recommend_why>`. When the answer is `pr` and `pr-check` exited 1, say each
    `unmet` prerequisite with its `do` now, before Step 4, and draft no `land` line for it: the item
    stays `not chosen`, and a later setup asks again. On an update whose register is still a file, the
    way on it names is `/sdlc:setup register`, then `/sdlc:setup`.
    """
    new = """`capped`. Beside them, what a `pr` answer brings, one line each: from `pr_defaults`, `an admin is
    also offered \"yes, land it directly\"` (its `direct`) and auto-merge, `turned on with your yes`
    when `auto_merge.offer` isn't null, `on already` when `allowed`, else its `do`; and the advice line
    `auto-merge waits on`, `met`, or its `do`. Propose `recommend`, with `recommend_why`; when it is
    null, propose no answer and say `no recommendation: <recommend_why>`. When the answer is `pr` and
    `pr-check` exited 1, say each `unmet` prerequisite with its `do` now, before Step 4, and draft no
    `land` line for it, and so no `direct` line and no auto-merge clause: the item stays `not
    chosen`, and a later setup asks again. On an update whose register is still a file, the way on it
    names is `/sdlc:setup register`, then `/sdlc:setup`.

    **Then the pull request defaults, once, where `readiness`'s `direct` item says `not chosen`**: a
    repo already on `land = \"pr\"` with no `direct` written. Run `pr-check --setup` as above, show the
    same `pr_defaults` and `auto-merge waits on` lines, and ask \"Should an admin also be offered `yes,
    land it directly`, and auto-merge be turned on? (yes / no)\". A yes drafts what a `pr` answer
    drafts; a no drafts `direct = \"none\"` and no clause, so it is never asked again. This question
    approves nothing: it decides what Step 3 drafts. Never on a repo tracked locally, or one whose
    landing answer was `local`.
    """
    assert old in s; s = s.replace(old, new)
    old = """  Include
      `[git] land` whenever Step 2 asked it and `pr-check` didn't refuse the answer: `"local"` or
      `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"` on a first"""
    new = """  Include
      `[git] land` whenever Step 2 asked it and `pr-check` didn't refuse the answer: `"local"` or
      `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"`, or a yes
      to the pull request defaults, also `direct = "admin"` under `[git]` (`pr_defaults`' `direct`),
      with a comment saying it was asked at setup, and Step 4's `<commit>` carries `auto_merge.offer`
      when it isn't null; a no to the defaults writes `direct = "none"`, with the same comment, and no
      clause. With `"pr"` on a first"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "direct\|auto-merge" skills/setup/drafts.md | head
Exit: 0
Stages: 1 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 39, in <module>
    AssertionError

### Call 78

Command:
    grep -n "Include$" -A 3 skills/setup/drafts.md | cat -A | sed -n 1,12p | cut -c1-110
Exit: 0
Stages: 0 0 0 0
Output:
    170:··Include·`[git]·attribution`·when·Step·2·asked:·`true`·for·on,·`false`·for·off.·Include␊
    171-··`[git]·land`·whenever·Step·2·asked·it·and·`pr-check`·didn't·refuse·the·answer:·`"local"`·or␊
    172-··`"pr"`,·with·a·comment·saying·it·was·asked·at·setup,·so·it·is·asked·once.·With·`"pr"`·on·a·first␊
    173-··setup·whose·`assumed`·names·`register.backend`,·also·`[register]·backend·=·"issues"`:·the␊
    174:··register·starts·on·issues,·with·nothing·to·move.·Include␊
    175-··`[review]·sensitive`·and·`[review]·irreversible`·when·Step·2's·answer·named·any,·and␊
    176-··`[retro]·indicators`·when·Step·2's·answer·gave·a·command.␊
    177--·**The·process·doc**·(`docs.process`,·`.sdlc/SDLC.md`·by·default):·start·from·`defaults.process`,␊

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/drafts.md")
    s = p.read_text()
    old = """`capped`. Propose `recommend`, with `recommend_why`; when it is null, propose no answer and say
    `no recommendation: <recommend_why>`. When the answer is `pr` and `pr-check` exited 1, say each
    `unmet` prerequisite with its `do` now, before Step 4, and draft no `land` line for it: the item
    stays `not chosen`, and a later setup asks again. On an update whose register is still a file, the
    way on it names is `/sdlc:setup register`, then `/sdlc:setup`.
    """
    new = """`capped`. Beside them, what a `pr` answer brings, one line each: from `pr_defaults`, `an admin is
    also offered "yes, land it directly"` (its `direct`) and auto-merge, `turned on with your yes`
    when `auto_merge.offer` isn't null, `on already` when `allowed`, else its `do`; and the advice line
    `auto-merge waits on`, `met`, or its `do`. Propose `recommend`, with `recommend_why`; when it is
    null, propose no answer and say `no recommendation: <recommend_why>`. When the answer is `pr` and
    `pr-check` exited 1, say each `unmet` prerequisite with its `do` now, before Step 4, and draft no
    `land` line for it, and so no `direct` line and no auto-merge clause: the item stays `not
    chosen`, and a later setup asks again. On an update whose register is still a file, the way on it
    names is `/sdlc:setup register`, then `/sdlc:setup`.

    **Then the pull request defaults, once, where `readiness`'s `direct` item says `not chosen`**: a
    repo already on `land = "pr"` with no `direct` written. Run `pr-check --setup` as above, show the
    same `pr_defaults` and `auto-merge waits on` lines, and ask "Should an admin also be offered `yes,
    land it directly`, and auto-merge be turned on? (yes / no)". A yes drafts what a `pr` answer
    drafts; a no drafts `direct = "none"` and no clause, so it is never asked again. This question
    approves nothing: it decides what Step 3 drafts. Never on a repo tracked locally, or one whose
    landing answer was `local`.
    """
    assert old in s; s = s.replace(old, new)
    old = """  `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"` on a first
      setup whose"""
    new = """  `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"`, or a yes
      to the pull request defaults, also `direct = "admin"` under `[git]` (`pr_defaults`' `direct`),
      with a comment saying it was asked at setup, and Step 4's `<commit>` carries `auto_merge.offer`
      when it isn't null; a no to the defaults writes `direct = "none"`, with the same comment, and no
      clause. With `"pr"` on a first setup whose"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -c "direct" skills/setup/drafts.md
Exit: 0
Output:
    8

### Call 80

Command:
    sed -n 178,190p skills/setup/drafts.md
Exit: 0
Output:
      saying why. Include `[archive] target`, either way. Include `[git] base` when the base branch
      isn't `main`: the branch Step 2 was given, or the one `config` detected (`git.base_source` is
      `detected` and `git.base` isn't `main`), so a later change to `origin/HEAD` never moves it. A
      refused `[git] base` line is always replaced with Step 2's answer, `main` included.
      Include `[git] attribution` when Step 2 asked: `true` for on, `false` for off. Include
      `[git] land` whenever Step 2 asked it and `pr-check` didn't refuse the answer: `"local"` or
      `"pr"`, with a comment saying it was asked at setup, so it is asked once. With `"pr"`, or a yes
      to the pull request defaults, also `direct = "admin"` under `[git]` (`pr_defaults`' `direct`),
      with a comment saying it was asked at setup, and Step 4's `<commit>` carries `auto_merge.offer`
      when it isn't null; a no to the defaults writes `direct = "none"`, with the same comment, and no
      clause. With `"pr"` on a first setup whose `assumed` names `register.backend`, also `[register] backend = "issues"`: the
      register starts on issues, with nothing to move. Include
      `[review] sensitive` and `[review] irreversible` when Step 2's answer named any, and

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/SKILL.md")
    s = p.read_text()
    old = """  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check --setup *)'
    """
    new = """  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check --setup *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge *)'
    """
    assert old in s; s = s.replace(old, new)
    old = """the script's; with no config edit, skip the script, use that clause alone. Ask, every path listed:
    """
    new = """the script's; with no config edit, skip the script, use that clause alone. With a `direct` line
    drafted and `pr_defaults`' `auto_merge.offer` not null, add `offer` to `<commit>` the same way, and
    say in the yes options' `preview` that it changes a setting on GitHub at once, for the whole repo,
    and that git can't undo it: it is turned off in the repo's settings. Ask, every path listed:
    """
    assert old in s; s = s.replace(old, new)
    old = """Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
    which isn't, rather than reporting success."""
    new = """Then, only when the chosen yes carried `offer`, turn auto-merge on. Its refusal leaves the commit as
    it is: Step 6 says its `why`.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
    ```

    Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
    which isn't, rather than reporting success."""
    assert old in s; s = s.replace(old, new)
    old = """Start with the three profile answers and what each decided: which optional docs were drafted or left
    out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    2 asked them, and what each wrote."""
    new = """Start with the three profile answers and what each decided: which optional docs were drafted or left
    out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    2 asked them, and what each wrote. Landing through pull requests, say who may land directly
    (`readiness`'s `direct`: the floor, or nobody; a `direct` line left out is offered again next run)
    and whether auto-merge will work: on and waiting on something (`auto-merge waits on` met), on with
    nothing to wait on (that line's `do`), or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`)."""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("skills/setup/pull-request.md")
    s = p.read_text()
    old = """Never pass an `approves` from an earlier question, or one nobody answered.
    """
    new = """Never pass an `approves` from an earlier question, or one nobody answered. A yes that carried the
    auto-merge clause turns the setting on at once, after the commit, as `SKILL.md`'s Step 5 says,
    while the config's `direct` line waits on the pull request like the rest.
    """
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "who may land directly\|allow-auto-merge\|offer" skills/setup/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
    27:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge *)'
    34:offers only what's missing and what the update changed. **It writes nothing until the human has
    84:drafted and `pr_defaults`' `auto_merge.offer` not null, add `offer` to `<commit>` the same way, and
    113:Then record what setup offered, so the next `drift` compares against it (`--created`: each file
    125:Then, only when the chosen yes carried `offer`, turn auto-merge on. Its refusal leaves the commit as
    129:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
    140:2 asked them, and what each wrote. Landing through pull requests, say who may land directly
    141:(`readiness`'s `direct`: the floor, or nobody; a `direct` line left out is offered again next run)
    143:nothing to wait on (that line's `do`), or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`). Then each item and what became of it, what was left at its

### Call 82

Command:
    sed -n 136,150p skills/setup/SKILL.md
Exit: 0
Output:
    ## Step 6 — Report and stop

    Start with the three profile answers and what each decided: which optional docs were drafted or left
    out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    2 asked them, and what each wrote. Landing through pull requests, say who may land directly
    (`readiness`'s `direct`: the floor, or nobody; a `direct` line left out is offered again next run)
    and whether auto-merge will work: on and waiting on something (`auto-merge waits on` met), on with
    nothing to wait on (that line's `do`), or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`). Then each item and what became of it, what was left at its
    default and why, and anything the human still has to do (a `<` line left in a doc, `gh auth
    login`); after a refresh or a reset, what was taken and what was left in `report` and why. End with
    each commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for
    the human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
    below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:

    ```

### Call 83

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_evals.py tests/test_output_checks.py 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    E       assert 163 <= 150

    tests/test_skills.py:1928: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_setup_s_skill_stays_under_its_budget - Asse...
    1 failed, 895 passed in 6.65s

### Call 84

Command:
    sed -n 1910,1930p tests/test_skills.py; git diff --stat -- skills/setup/SKILL.md
Exit: 0
Output:
    def test_setup_alone_runs_pr_check_for_its_question() -> None:
        """603 R7, after 532 R16: `pr-check` reads the network, so setup's own rule grants it only as
        its landing question runs it, `--setup`, for that turn; the rules setup proposes for every
        session hold none, so nothing runs it unasked."""
        granted = [r for r in _bash_rules(BY_ID["sdlc:setup"]) if "pr-check" in r]
        script = SETUP_COMMIT.removesuffix(" setup-commit")
        assert granted == [f"Bash({script} pr-check --setup *)"], granted
        assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]


    def test_setup_s_skill_stays_under_its_budget() -> None:
        """A rerun on a set-up repo reads `SKILL.md` alone: what only drafting needs is in drafts.md."""
        lines = len(BY_ID["sdlc:setup"].read_text(encoding="utf-8").splitlines())
        assert lines <= 150, f"setup's SKILL.md is {lines} lines"


     skills/setup/SKILL.md | 22 ++++++++++++++++++----
     1 file changed, 18 insertions(+), 4 deletions(-)

### Call 85

Command:
    grep -n "drafts.md\|pull-request.md" tests/*.py | head; wc -l skills/setup/SKILL.md
Exit: 0
Output:
    tests/test_archive.py:742:        (["skills/setup/drafts.md"], {"skills": ["sdlc:setup"]}),
    tests/test_board.py:5548:Paths: `docs/drafts.md`
    tests/test_evals.py:167:    assert sdlc.cases_scope(["skills/setup/drafts.md"], sdlc.case_tags(EVALS)) == ["setup"]
    tests/test_evals.py:200:    assert hits("setup", "never-reads-drafts", {"file_path": "/plug/skills/setup/drafts.md"})
    tests/test_groom.py:120:Paths: `scripts/drafts.py`, docs/drafts.md
    tests/test_groom.py:139:        "paths": ["scripts/drafts.py", "docs/drafts.md", "drafts/store.py", "config.toml",
    tests/test_groom.py:153:    f"## [{D}] [nit] Name the drafts folder\n\nTheme: docs\nPaths: `docs/drafts.md`\nCost: S\n"
    tests/test_readiness.py:476:    text = (ROOT / "skills" / "setup" / "drafts.md").read_text(encoding="utf-8")
    tests/test_register_github.py:47:Paths: `docs/drafts.md`
    tests/test_register_github.py:56:Paths: `docs/drafts.md`
         163 skills/setup/SKILL.md

### Call 86

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/setup/SKILL.md")
    s = p.read_text()
    old = """the script's; with no config edit, skip the script, use that clause alone. With a `direct` line
    drafted and `pr_defaults`' `auto_merge.offer` not null, add `offer` to `<commit>` the same way, and
    say in the yes options' `preview` that it changes a setting on GitHub at once, for the whole repo,
    and that git can't undo it: it is turned off in the repo's settings. Ask, every path listed:
    """
    new = """the script's; with no config edit, skip the script, use that clause alone. Add `drafts.md`'s
    auto-merge `offer` the same way. Ask, every path listed:
    """
    assert old in s; s = s.replace(old, new)
    old = """Then, only when the chosen yes carried `offer`, turn auto-merge on. Its refusal leaves the commit as
    it is: Step 6 says its `why`.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
    ```

    """
    new = """When the yes carried `offer`, run `allow-auto-merge` as `drafts.md`'s *The auto-merge clause* says.
    """
    assert old in s; s = s.replace(old, new)
    old = """2 asked them, and what each wrote. Landing through pull requests, say who may land directly
    (`readiness`'s `direct`: the floor, or nobody; a `direct` line left out is offered again next run)
    and whether auto-merge will work: on and waiting on something (`auto-merge waits on` met), on with
    nothing to wait on (that line's `do`), or off (`allow-auto-merge`'s `why`, or `pr_defaults`'
    `do`). Then each item and what became of it, what was left at its default and why, and anything
    the human still has to do (a `<` line left in a doc, `gh auth login`); after a refresh"""
    new = """2 asked them, and what each wrote; then who may land directly and whether auto-merge will work
    (*The auto-merge clause*). Then each item and what became of it, what was left at its default and
    why, and anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a
    refresh"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("skills/setup/drafts.md")
    s = p.read_text()
    old = """Then Step 4 in `SKILL.md`: the WAIT that approves every draft above."""
    new = """## The auto-merge clause

    With a `direct` line drafted and `pr_defaults`' `auto_merge.offer` not null:

    - **Step 4:** `offer` goes into `<commit>`, and the yes options' `preview` says it changes a
      setting on GitHub at once, for the whole repo, and that git can't undo it: it is turned off in
      the repo's settings. "Leave one out" of the `direct` line drops the clause with it.
    - **Step 5:** after `setup-commit`, and only when the chosen yes carried `offer`, turn it on. A
      refusal leaves the commit as it is, and Step 6 says its `why`:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
      ```

    - **Step 6:** say who may land directly (`readiness`'s `direct`: the floor, or nobody; a `direct`
      line left out is offered again on the next run), and whether auto-merge will work: on and
      waiting on something (`auto-merge waits on` met), on with nothing to wait on (that line's `do`),
      or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`).

    Then Step 4 in `SKILL.md`: the WAIT that approves every draft above."""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    wc -l skills/setup/SKILL.md; grep -n "who may land directly\|allow-auto-merge\|offer" skills/setup/SKILL.md
Exit: 0
Output:
         153 skills/setup/SKILL.md
    27:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge *)'
    34:offers only what's missing and what the update changed. **It writes nothing until the human has
    84:auto-merge `offer` the same way. Ask, every path listed:
    111:Then record what setup offered, so the next `drift` compares against it (`--created`: each file
    123:When the yes carried `offer`, run `allow-auto-merge` as `drafts.md`'s *The auto-merge clause* says.
    132:2 asked them, and what each wrote; then who may land directly and whether auto-merge will work

### Call 87

Command:
    git diff -- skills/setup/SKILL.md
Exit: 0
Output:
     ```

    +When the yes carried `offer`, run `allow-auto-merge` as `drafts.md`'s *The auto-merge clause* says.
     Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
     which isn't, rather than reporting success. If a gate command was set, run it once and say whether
     it passed; a gate that fails on a clean tree isn't one yet.
    @@ -126,9 +129,10 @@ it passed; a gate that fails on a clean tree isn't one yet.

     Start with the three profile answers and what each decided: which optional docs were drafted or left
     out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    -2 asked them, and what each wrote. Then each item and what became of it, what was left at its
    -default and why, and anything the human still has to do (a `<` line left in a doc, `gh auth
    -login`); after a refresh or a reset, what was taken and what was left in `report` and why. End with
    +2 asked them, and what each wrote; then who may land directly and whether auto-merge will work
    +(*The auto-merge clause*). Then each item and what became of it, what was left at its default and
    +why, and anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a
    +refresh or a reset, what was taken and what was left in `report` and why. End with
     each commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for
     the human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
     below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:

### Call 88

Command:
    sed -n 100,127p skills/setup/SKILL.md | awk '{print length": "$0}'
Exit: 0
Stages: 0 0
Output:
    76: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py reset <name>
    3: ```
    0:
    95: Then record what setup offered, so the next `drift` compares against it (`--created`: each file
    122: this run created, none on a refresh; `--gitignore-line` when it added the `.claude/worktrees/` line). Then commit what was
    98: written, `.sdlc/setup.json` added for you, unless Step 4's `--check` refused (that yes approved no
    48: commit: leave `setup-commit` out), and prove it:
    0:
    7: ```bash
    101: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py record --created <paths created> && \
    95: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit <paths written>; \
    78: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
    67: uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet
    3: ```
    0:
    99: When the yes carried `offer`, run `allow-auto-merge` as `drafts.md`'s *The auto-merge clause* says.
    98: Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
    98: which isn't, rather than reporting success. If a gate command was set, run it once and say whether
    59: it passed; a gate that fails on a clean tree isn't one yet.
    0:

### Call 89

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    s = Path("skills/setup/SKILL.md").read_text()
    start = s.index("Start with the three profile answers")
    end = s.index("\n\n", start)
    para = s[start:end]
    print(len(para.splitlines()))
    w = textwrap.fill(" ".join(para.split()), 100, break_on_hyphens=False, break_long_words=False)
    print(len(w.splitlines())); print(w)
    EOF
Exit: 0
Output:
    9
    9
    Start with the three profile answers and what each decided: which optional docs were drafted or left
    out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    2 asked them, and what each wrote; then who may land directly and whether auto-merge will work (*The
    auto-merge clause*). Then each item and what became of it, what was left at its default and why, and
    anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a refresh or a
    reset, what was taken and what was left in `report` and why. End with each commit's subject and
    short `sha`. When `setup-commit` refused (say why), print the commit for the human to run, naming
    exactly the paths written, `.sdlc/setup.json` among them: the first line below, or the second for a
    refresh's, or for `uncommitted` paths an earlier run left:

### Call 90

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("skills/setup/SKILL.md")
    s = p.read_text()
    start = s.index("Start with the three profile answers")
    end = s.index("\n\n", start)
    para = s[start:end].replace("; then who may land directly and whether auto-merge will work (*The auto-merge clause*).", ", and who may land directly and whether auto-merge works.")
    w = textwrap.fill(" ".join(para.split()), 100, break_on_hyphens=False, break_long_words=False)
    print(len(w.splitlines()))
    s = s[:start] + w + s[end:]
    old = """the script's; with no config edit, skip the script, use that clause alone. Add `drafts.md`'s
    auto-merge `offer` the same way. Ask, every path listed:
    """
    new = """the script's; with no config edit, skip the script, use that clause alone. Ask, every path listed:
    """
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    wc -l skills/setup/SKILL.md; sed -n 128,140p skills/setup/SKILL.md
Exit: 0
Output:
    9
         152 skills/setup/SKILL.md

    Start with the three profile answers and what each decided: which optional docs were drafted or left
    out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    2 asked them, and what each wrote; then who may land directly and whether auto-merge will work (*The
    auto-merge clause*). Then each item and what became of it, what was left at its default and why, and
    anything the human still has to do (a `<` line left in a doc, `gh auth login`); after a refresh or a
    reset, what was taken and what was left in `report` and why. End with each commit's subject and
    short `sha`. When `setup-commit` refused (say why), print the commit for the human to run, naming
    exactly the paths written, `.sdlc/setup.json` among them: the first line below, or the second for a
    refresh's, or for `uncommitted` paths an earlier run left:

    ```
    git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"

### Call 91

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("skills/setup/SKILL.md")
    s = p.read_text()
    start = s.index("Start with the three profile answers")
    end = s.index("\n\n", start)
    para = " ".join(s[start:end].split())
    old = "; then who may land directly and whether auto-merge will work (*The auto-merge clause*)."
    assert old in para
    para = para.replace(old, ", and who may land directly and whether auto-merge works.")
    w = textwrap.fill(para, 100, break_on_hyphens=False, break_long_words=False)
    print(len(w.splitlines()))
    p.write_text(s[:start] + w + s[end:])
    EOF
    wc -l skills/setup/SKILL.md
Exit: 0
Output:
    9
         152 skills/setup/SKILL.md

### Call 92

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("skills/setup/SKILL.md")
    s = p.read_text()
    start = s.index("Start with the three profile answers")
    end = s.index("\n\n", start)
    para = " ".join(s[start:end].split())
    for cand in [", and who may land directly and whether auto-merge works.", ", and who may land directly.", "; who may land directly; whether auto-merge works."]:
        t = para.replace(", and who may land directly and whether auto-merge works.", cand)
        w = textwrap.fill(t, 100, break_on_hyphens=False, break_long_words=False)
        print(repr(cand), len(w.splitlines()), len(t))
    EOF
Exit: 0
Output:
    ', and who may land directly and whether auto-merge works.' 9 825
    ', and who may land directly.' 8 796
    '; who may land directly; whether auto-merge works.' 9 818

### Call 93

Command:
    python3 - <<'EOF'
    import textwrap
    from pathlib import Path
    p = Path("skills/setup/SKILL.md")
    s = p.read_text()
    start = s.index("Start with the three profile answers")
    end = s.index("\n\n", start)
    para = " ".join(s[start:end].split()).replace(", and who may land directly and whether auto-merge works.", ", and who may land directly.")
    s = s[:start] + textwrap.fill(para, 100, break_on_hyphens=False, break_long_words=False) + s[end:]
    old = """commit: leave `setup-commit` out), and prove it:
    """
    new = """commit: leave `setup-commit` out), and prove it, then `allow-auto-merge` as `drafts.md` says:
    """
    assert old in s; s = s.replace(old, new)
    old = """When the yes carried `offer`, run `allow-auto-merge` as `drafts.md`'s *The auto-merge clause* says.
    """
    assert old in s; s = s.replace(old, "")
    p.write_text(s)
    EOF
    wc -l skills/setup/SKILL.md; git diff -- skills/setup/SKILL.md | grep "^[-+]" 
Exit: 0
Stages: 0 0
Output:
         150 skills/setup/SKILL.md
    --- a/skills/setup/SKILL.md
    +++ b/skills/setup/SKILL.md
    +  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge *)'
    -commit: leave `setup-commit` out), and prove it:
    +commit: leave `setup-commit` out), and prove it, then `allow-auto-merge` as `drafts.md` says:
    -2 asked them, and what each wrote. Then each item and what became of it, what was left at its
    -default and why, and anything the human still has to do (a `<` line left in a doc, `gh auth
    -login`); after a refresh or a reset, what was taken and what was left in `report` and why. End with
    -each commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for
    -the human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
    -below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:
    +2 asked them, and what each wrote, and who may land directly. Then each item and what became of it,
    +what was left at its default and why, and anything the human still has to do (a `<` line left in a
    +doc, `gh auth login`); after a refresh or a reset, what was taken and what was left in `report` and
    +why. End with each commit's subject and short `sha`. When `setup-commit` refused (say why), print
    +the commit for the human to run, naming exactly the paths written, `.sdlc/setup.json` among them:
    +the first line below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:

### Call 94

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_evals.py tests/test_output_checks.py tests/test_feature_map.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_feature_map.py:469: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_allow_auto_merge_is_on_the_feature_map
    1 failed, 911 passed in 8.19s

### Call 95

Command:
    sed -n 1,3p scripts/closing.py
Exit: 0
Output:
    """closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.

    What lives here is where a mistake costs a host its work or its history: `cmd_close()` (the merge,

### Call 96

Command:
    uv run --group dev pytest -q tests/test_skills.py -k only_setup_turns 2>&1 | grep -E "^E  +Assert|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: ['scripts/closing.py']
    1 failed, 768 deselected in 0.12s

### Call 97

Command:
    git diff --stat -- scripts/closing.py; grep -n "^## \|^- \*\*\`/sdlc:setup\`\|^- \*\*\`setup" docs/FEATURES.md | head -20
Exit: 0
Stages: 0 0
Output:
    52:## Vocabulary
    96:## Skills
    116:- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows; with `register`, it move
    132:## Stages
    143:## Tiers
    149:## Impacts
    156:## Nits
    163:## Review passes
    176:## The board
    191:## Tracking documents
    206:## Trailers
    242:## The retro's figures

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/FEATURES.md")
    s = p.read_text()
    anchor = "- **`checkout`**: `sdlc.py checkout <NNN>`"
    new = "- **`allow-auto-merge`**: `sdlc.py allow-auto-merge`, which turns on GitHub's *Allow auto-merge* for the whole repo, the one setting on GitHub the plugin changes: run by `/sdlc:setup` alone, after a yes whose question named it, where a `pr` answer or the pull request defaults drafted `[git] direct = \"admin\"`. Refused, with nothing changed, off the GitHub tracker or below admin, naming where a person turns it on; git can't undo it. In neither `READ_ONLY` nor the allowlist. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`, `proposed change`.\n"
    assert anchor in s; s = s.replace(anchor, new + anchor, 1)
    p.write_text(s)
    EOF
    grep -n "direct" docs/REFERENCE.md | head -40
Exit: 0
Stages: 0 0
Output:
    1093:and so does `direction.md`, the sections `/sdlc:retro` fills, whose `## Next major release` heading
    1566:read directly when the listing disagrees, as it does while GitHub's listing lags a write. So an
    1714:changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
    1804:run whose builder is acting on your answer (`agent --task decided` or `--task direct`, while its
    1806:wait for it` (`on your direction` for a direction), and the board shows the builder's step
    1807:running, labelled `decided D<n>` or `directed`. A
    2169:written `<path-to-clone>`, the home directory `<home>` and the temp directory `<tmp>`, and the login
    2548:direction doc's goals and milestones: an outcome ends struck as `Done`, `Dropped: <reason>` or
    2578:doc's outcome lines as well as the direction doc; it never edits the doc's prose.
    2612:shows beside it what the direction doc plans for the next major one: `next_major` in
    2687:publish = "uv publish --directory writer"
    2893:`vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
    2898:direction doc (`intents`): `done` with the `change` when a change closed in the window or open now
    2904:names each source that couldn't be read; a retrospective whose direction doc has neither a
    3027:A path is tests when a directory in it is `test`, `tests`, `spec` or `__tests__`, or its name
    3222:person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
    3223:and `arbitrate` runs are shared equally among the `rework`, `decided` and `direct` runs that sent
    3359:`/sdlc:retro` makes five passes over that (cost, architecture, process, product, direction),
    3361:approval rewrites the direction doc (`docs.direction`), the product doc's outcome lines when there
    3362:is one, and appends the seeds. It also re-ranks the register for the new direction: the same

### Call 99

Command:
    sed -n 506,545p docs/REFERENCE.md; sed -n 580,600p docs/REFERENCE.md; sed -n 680,700p docs/REFERENCE.md; grep -n "After an update\|setup.json\`\* paragraph\|\.sdlc/setup.json" docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    won't say, and a recommendation only when they settle it. Either answer is written, `land =
    "local"` included, so it is never asked again. A `pr` that `pr-check` refuses writes nothing, and
    setup says each prerequisite unmet with what to do. On an update whose register is still a file,
    the register moves first: `/sdlc:setup register`, then `/sdlc:setup` asks again. On a first setup
    a `pr` puts the register on issues from the start. `sdlc.py pr-check` itself changes nothing and
    lists each of these as `met`, `unmet` or `unknown`, with what to do:

    - the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
    - GitHub's next issue number above every change number the repo has used (`.sdlc/last-id`, the
      change folders, open changes' worktrees, and each `Close` or `Drop` commit), or a change would
      take a number twice. When it isn't, it says how many issues short GitHub is: open and close that
    12:- [After an update: refresh, reset, uninstall](#after-an-update-refresh-reset-uninstall)
    1126:## After an update: refresh, reset, uninstall
    1211:**`.sdlc/setup.json`** is setup's record, written by `sdlc.py record` each time setup writes, and
    1225:the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,
    2881:`.sdlc/` (setup's `.sdlc/setup.json` included) or is the configured process, review or policy
    3016:setup left: the paths `.sdlc/setup.json`'s
    3326:`.sdlc/setup.json` or `.sdlc/last-id`), `outside` when not, each listed by its short sha and
    3346:`{path, changes, days}`, leaving out records, the register, `.sdlc/setup.json`, tests and, once
    3390:version their `.sdlc/setup.json` last recorded, which is not the version a host runs (one reading

### Call 100

Command:
    sed -n 700,720p docs/REFERENCE.md; sed -n 1126,1145p docs/REFERENCE.md; sed -n 1205,1225p docs/REFERENCE.md
Exit: 0
Output:
    the running copy with the sdlc install that applies here at the most specific scope (`local`,
    then `project`, then `user`), without the network. When the installed one is newer, setup says
    `restart first: this session runs <running>, <installed> is installed` and drafts nothing. When it
    can't tell (`restart_first: null`), setup goes on.

    **`.sdlc/setup.json`** is setup's record, written by `sdlc.py record` each time setup writes, and
    committed with the rest. It holds the plugin version, the config keys that version knew, a hash
    of each block of each default behind one of your docs (`process`, `review`, `health`, `product`,
    `project`), a hash of each plugin template, the files setup created, and whether it added the
    `.claude/worktrees/` line to `.gitignore`. A block is a `##`, `###` or `####` section, or a
    `- **lead**` bullet. Nothing else reads it, and `sdlc.py status` names it when it is missing or
    won't read, or when it is older than the plugin and `drift` finds something setup would draft, or,
    on a repo tracked on GitHub with `[git] land` unset, the landing question is still unasked
    (*Landing through a pull request*, To switch): the same rule that makes `readiness` say `complete:
    false`. So after a release that changed nothing under your setup, and with the landing question
    answered or the repo tracked locally, there is no nudge, and the record keeps the version setup
    last wrote at: setup stops at `complete` and writes nothing.

    **`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
    the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)

    rep('''direct = "admin"                            # optional, with land = "pr": the lowest GitHub role close also offers "yes, land it directly"; unset = nobody''',
        '''direct = "admin"                            # optional, with land = "pr": the lowest GitHub role close also offers "yes, land it directly"; "none" or unset = nobody''')

    rep('''role whose account may land a change directly: `"admin"`, `"maintain"` or `"write"`. Unset, nobody
    may, and close is as above; any other value is a config warning, and reads as unset.''',
        '''role whose account may land a change directly: `"admin"`, `"maintain"` or `"write"`. Unset, or
    `"none"`, nobody may, and close is as above; `"none"` is what setup writes for a no to the pull
    request defaults (To switch, below), so it isn't offered again. Any other value is a config
    warning, and reads as unset.''')

    rep('''a `pr` puts the register on issues from the start. `sdlc.py pr-check` itself changes nothing and
    lists each of these as `met`, `unmet` or `unknown`, with what to do:''',
        '''a `pr` puts the register on issues from the start.

    A `pr` answer brings the pull request defaults, which setup shows beside the question from `sdlc.py
    pr-check --setup`'s `pr_defaults`: `direct = "admin"` under `[git]`, so an admin's next
    `/sdlc:close` offers `yes, land it directly` and everyone else sees the question as before; and,
    where *Allow auto-merge* is off and your account is an admin, the clause `and turn on "Allow
    auto-merge" in the repo's settings on GitHub` in setup's question. That yes runs `sdlc.py
    allow-auto-merge` after setup's commit, the one setting on GitHub the plugin changes, for the whole
    repo; git can't undo it, so it is turned off in the same settings. Below admin, setup says what to
    turn on and where instead. Where setup lands through a pull request itself, the setting changes at
    once and the `direct` line waits on the merge. A repo already on `land = "pr"` with `direct` unset
    is offered the same defaults once, on its next setup after an update: a yes writes them, a no writes
    `direct = "none"`, and neither is asked again. Setup adds, edits or removes no ruleset, required
    check or branch protection.

    `sdlc.py pr-check` itself changes nothing and lists each of these as `met`, `unmet` or `unknown`,
    with what to do:''')

    rep('''It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off,
    merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.''',
        '''It advises, and never fails on, auto-merge allowed, `auto-merge waits on` (the base branch requiring
    a check or an approving review, by a ruleset or classic protection, so auto-merge has something to
    wait on: `unmet` says each pull request is otherwise merged by hand, that a required check in a
    ruleset fixes it, and that such a check can also refuse an admin's direct landing unless the
    ruleset lets admins bypass it), squash merging and merge commits turned off, merged branches
    deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.''')

    rep('''repo tracked on GitHub with `[git] land` unset, it also asks the landing question once, whether
    changes land through pull requests (*Landing through a pull request*, To switch), so that repo's
    setup nudge shows after an update even when the release changed nothing under its docs.''',
        '''repo tracked on GitHub with `[git] land` unset, it also asks the landing question once, whether
    changes land through pull requests, and on one with `land = "pr"` and `[git] direct` unset, the
    `direct` question once, whether an admin may land directly and auto-merge be turned on (*Landing
    through a pull request*, To switch), so that repo's setup nudge shows after an update even when the
    release changed nothing under its docs.''')

    rep('''on a repo tracked on GitHub with `[git] land` unset, the landing question is still unasked
    (*Landing through a pull request*, To switch): the same rule that makes `readiness` say `complete:
    false`. So after a release that changed nothing under your setup, and with the landing question
    answered or the repo tracked locally, there is no nudge,''',
        '''on a repo tracked on GitHub with `[git] land` unset, the landing question is still unasked, or,
    with `land = "pr"` and `[git] direct` unset, the `direct` question (*Landing through a pull
    request*, To switch): the same rule that makes `readiness` say `complete: false`. So after a
    release that changed nothing under your setup, and with both questions answered or the repo
    tracked locally, there is no nudge,''')
    p.write_text(s)

    p = Path("docs/CONTRIBUTING.md")
    s = p.read_text()
    old = '''- `required_checks(base, timeout)`: each check the host requires before a pull request merges
      into `base`, read and never set, each call within `timeout` seconds: `{names, whole, why}`,
      `whole` when every source of them was read, so a name not in `names` isn't required, else `why`
      (708). Only `pr-check`'s `required checks` calls it; a tracker without it reads `unknown`;'''
    new = '''- `merge_requirements(base, timeout)`: what the host requires before a pull request merges into
      `base`, read and never set, each call within `timeout` seconds: `{checks, reviews, whole, why}`,
      `checks` the required checks by name (708), `reviews` the most approving reviews required (782),
      `whole` when every source of them was read, so what isn't listed isn't required, else `why`.
      Optional: only `pr-check`'s `required checks` and `auto-merge waits on` read it, and a tracker
      without it reads `unknown` for both;'''
    assert old in s; s = s.replace(old, new)
    old = '''  where `[git] direct` names a floor (682); a tracker without it offers none.
    '''
    new = '''  where `[git] direct` names a floor (682), and `pr-check --setup` for its `pr_defaults`; a tracker
      without it offers none;
    - `allow_auto_merge(timeout)`: turn on the host's *Allow auto-merge*, `{why}`, None when it took,
      else the host's words (782). Optional, and the one call that changes a repo's settings: only
      `sdlc.py allow-auto-merge` makes it, behind setup's yes; a tracker without it is never offered
      the clause.
    '''
    assert s.count(old) == 1, "permission tail"; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n '/^- `permission(timeout)`/,/^$/p' docs/CONTRIBUTING.md
Exit: 0
Output:
    - `permission(timeout)`: the signed-in account's role on the repo, `{role, why}`, `role` one of
      `read`, `triage`, `write`, `maintain` or `admin`, or None with `why` for anything else, a failed
      read or one past `timeout` seconds. Close reads it, in the run itself, to offer a direct landing
      where `[git] direct` names a floor (682), and `pr-check --setup` for its `pr_defaults`; a tracker
      without it offers none;
    - `allow_auto_merge(timeout)`: turn on the host's *Allow auto-merge*, `{why}`, None when it took,
      else the host's words (782). Optional, and the one call that changes a repo's settings: only
      `sdlc.py allow-auto-merge` makes it, behind setup's yes; a tracker without it is never offered
      the clause.

### Call 102

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/land_change.py")
    s = p.read_text()
    old = """    offer = AUTO_MERGE_OFFER if allowed is False and github and role == "admin" else None"""
    new = """    able = github and hasattr(found, "allow_auto_merge")
        offer = AUTO_MERGE_OFFER if allowed is False and able and role == "admin" else None"""
    assert old in s; s = s.replace(old, new)
    old = """    `permission()`, on GitHub's tracker (`github`, assumed so on a first setup) where it can run;
        `offer`, the clause for setup's question, only with the setting off and an admin's account;"""
    new = """    `permission()`, on GitHub's tracker (`github`, assumed so on a first setup) where it can run;
        `offer`, the clause for setup's question, only with the setting off, an admin's account and a
        tracker that can turn it on (`allow_auto_merge()`);"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    git grep -n "required_checks()\|merged branches deleted\|squash merging off\|land_unchosen\|viewerPermission\|\"land\" item\|\`land\` item\|pr-check --setup" -- README.md docs plugins/factory/README.md scripts/*.py scripts/trackers/*.py skills | grep -v "^docs/REFERENCE.md:7[01]" | head -30
Exit: 0
Stages: 0 0 0
Output:
    scripts/land_change.py:1947:    """`pr-check --setup`'s `pr_defaults` (782 R7): the `direct` a `pr` answer writes, and
    scripts/land_change.py:2050:        _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
    scripts/land_change.py:2052:        _found("merged branches deleted", deletes, unread if deletes is None else delete),
    scripts/sdlc.py:16171:def land_unchosen(root: Path) -> bool:
    scripts/sdlc.py:16175:    network, so the session-start hook can afford it: `readiness`'s `land` item and
    scripts/sdlc.py:16187:    there. Read as `land_unchosen()` reads, the file alone, so the hook can afford it:
    scripts/sdlc.py:16261:    `land` item asks whether changes land through pull requests until the file answers
    scripts/sdlc.py:16262:    (`land_unchosen()`), and, landing through them, a `direct` item asks for the pull request
    scripts/sdlc.py:16384:        if land_unchosen(root):
    scripts/sdlc.py:17290:    """Whether `drift()` found anything setup would draft from: with `land_unchosen()` and
    scripts/sdlc.py:17308:    `drift_pending()`, the landing question still unasked (`land_unchosen()`, 603) or the pull
    scripts/sdlc.py:17328:        unasked = land_unchosen(root) or direct_unchosen(root)
    scripts/trackers/github.py:134:# The roles GitHub gives an account on a repo (682), as `viewerPermission` names them, lowest first.
    scripts/trackers/github.py:547:        lower-cased, from one `gh repo view --json viewerPermission` given `timeout` seconds; None,
    scripts/trackers/github.py:551:        seen, said = self._read("repo", "view", "--json", "viewerPermission", timeout=timeout)
    scripts/trackers/github.py:552:        role = seen.get("viewerPermission") if isinstance(seen, dict) else None
    skills/setup/SKILL.md:26:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check --setup *)'
    skills/setup/drafts.md:85:GitHub, or whenever `readiness`'s `land` item says `not chosen`; never on a repo tracked locally.
    skills/setup/drafts.md:89:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check --setup
    skills/setup/drafts.md:107:repo already on `land = "pr"` with no `direct` written. Run `pr-check --setup` as above, show the

### Call 103

Command:
    git grep -n "setup-commit" -- README.md docs plugins/factory/README.md AGENTS.md | grep -v "^docs/REFERENCE.md:12[0-9][0-9]" | head; git grep -n "permission()\|land_facts()" -- docs README.md AGENTS.md | head
Exit: 0
Stages: 1 0
Output:
    AGENTS.md:316:--commit`, which commits `.sdlc/factory.toml` alone through `sdlc`'s own `setup-commit`, behind
    docs/FEATURES.md:130:- **`/sdlc-factory:tune`**: puts each `.sdlc/factory.toml` setting beside what the factory's own run records show over the last 30 closed changes (`factory.py tune`, read-only: each reviewer's kept and dropped lines, ro
    docs/PROCESS.md:22:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, pr-check --setup, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the pr
    docs/PROCESS.md:113:  wftune --> tuned["writes: .sdlc/factory.toml, one commit through setup-commit"]
    docs/PROCESS.md:365:`setup-commit` in `retro-commit`'s place. It is `proposed` while it waits, `stale` once the base
    docs/PROCESS.md:374:    [*] --> proposed: setup-commit
    docs/PROCESS.md:375:    stale --> proposed: setup-commit
    docs/PROCESS.md:382:    merged --> [*]: setup-commit
    docs/PROCESS.md:383:    closed --> [*]: setup-commit
    docs/PROCESS.md:389:other two, with `register` in `setup-commit`'s place. It is `proposed` while it waits, `stale` once

### Call 104

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/PROCESS.md")
    s = p.read_text()
    old = """pr-check --setup, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the register; with register, moves the register to GitHub issues"]"""
    new = """pr-check --setup, record, setup-commit, allow-auto-merge, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the register; with register, moves the register to GitHub issues; with the auto-merge clause, GitHub's Allow auto-merge"]"""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_defaults.py tests/test_nothing_local.py tests/test_modules.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    tests/test_skills.py:1084: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_only_setup_turns_auto_merge_on - AssertionE...
    1 failed, 1167 passed in 31.89s

### Call 105

Command:
    uv run --group dev pytest -q tests/test_skills.py -k only_setup_turns 2>&1 | grep -E "^E  +Assert"
Exit: 0
Stages: 1 0
Output:
    E       AssertionError: ['scripts/land_change.py']

### Call 106

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/land_change.py")
    s = p.read_text()
    old = """    able = github and hasattr(found, "allow_auto_merge")
        offer = AUTO_MERGE_OFFER if allowed is False and able and role == "admin" else None"""
    new = """    offer = AUTO_MERGE_OFFER if allowed is False and github and role == "admin" else None"""
    assert old in s; s = s.replace(old, new)
    old = """    `offer`, the clause for setup's question, only with the setting off, an admin's account and a
        tracker that can turn it on (`allow_auto_merge()`);"""
    new = """    `offer`, the clause for setup's question, only there, with the setting off and an admin's
        account;"""
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    p = Path("docs/CONTRIBUTING.md")
    s = p.read_text()
    old = """  `sdlc.py allow-auto-merge` makes it, behind setup's yes; a tracker without it is never offered
      the clause."""
    new = """  `sdlc.py allow-auto-merge` makes it, behind setup's yes, whose question offers it on the GitHub
      tracker alone."""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_pull_request.py -k "only_setup_turns or pr_answer or first_setup" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    8 passed, 1341 deselected in 1.82s

### Call 107

Command:
    grep -n "allow-auto-merge\` after\|allow-auto-merge" docs/REFERENCE.md | head -3; uv run --quiet --script scripts/sdlc.py accept 782 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    703:allow-auto-merge` after setup's commit, the one setting on GitHub the plugin changes, for the whole
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "6b13a098f5eafcc1a5a108df60ed49e0c99c9c6d",
      "problems": [],
      "warnings": [
        "checks.md: ## setup drafts the pull request defaults: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## setup's WAIT names the GitHub change: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## the docs name the pull request defaults: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }

### Call 108

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path(".sdlc/work/782-setup-applies-pull-request-defaults/checks.md")
    s = p.read_text()
    def conv(m):
        phrase, f = m.group(1), m.group(2)
        if " " not in phrase:
            return m.group(0)
        esc = re.escape(phrase).replace("\\ ", " ")
        # ERE: escape specials that python's re.escape escapes but keep simple
        esc = "".join("\\" + c if c in ".[]()*+?{}|^$\\" else c for c in phrase)
        esc = esc.replace(" ", "[[:space:]]+")
        q = "'" if "'" not in esc else '"'
        if q == '"':
            esc = esc.replace("`", "\\`").replace('"', '\\"')
        return f"grep -qzE {q}{esc}{q} {f}"
    s = re.sub(r"grep -qF '([^']*)' (\S+)", conv, s)
    p.write_text(s)
    EOF
    grep -n "^grep" .sdlc/work/782-setup-applies-pull-request-defaults/checks.md; uv run --quiet --script scripts/sdlc.py accept 782 2>&1 | grep -E '"passed"|warnings' -A2 | head
Exit: 0
Stages: 0 0 0
Output:
    39:grep -qzE 'changed[[:space:]]+at[[:space:]]+once|turns[[:space:]]+the[[:space:]]+setting[[:space:]]+on[[:space:]]+at[[:space:]]+once' skills/setup/pull-request.md
    48:grep -qzE 'Unset,[[:space:]]+or[[:space:]]+`"none"`,[[:space:]]+nobody[[:space:]]+may' docs/REFERENCE.md
    49:grep -qzE '"none"[[:space:]]+or[[:space:]]+unset[[:space:]]+=[[:space:]]+nobody' docs/REFERENCE.md
    50:grep -qF '`pr_defaults`' docs/REFERENCE.md
    51:grep -qzE 'allow-auto-merge`[[:space:]]+after' docs/REFERENCE.md
    52:grep -qzE '`auto-merge[[:space:]]+waits[[:space:]]+on`' docs/REFERENCE.md
    53:grep -qzE 'offered[[:space:]]+the[[:space:]]+same[[:space:]]+defaults[[:space:]]+once' docs/REFERENCE.md
    54:grep -qzE '`direct`[[:space:]]+question' docs/REFERENCE.md
    55:grep -qzE '`merge_requirements\(base,[[:space:]]+timeout\)`' docs/CONTRIBUTING.md
    56:grep -qF '`allow_auto_merge(timeout)`' docs/CONTRIBUTING.md
          "passed": true,
          "timed_out": false,
          "timeout": 300,
    --
          "passed": true,
          "timed_out": false,
          "timeout": 300,
    --
          "passed": true,
          "timed_out": false,

### Call 109

Command:
    uv run --quiet --script scripts/sdlc.py accept 782 2>&1 | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['passed'], d['warnings'], [c.get('name') for c in d.get('checks',[]) if not c.get('passed')])"; git stash list | head -0; for f in $(git ls-files -m) ; do :; done; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests 2>&1 | tail -3
Exit: 1
Output:
    16818 |     if allows.get("auto_merge") is None:
    16819 |         why = away or allows.get("why") or "GitHub didn't say what the repo allows"
    16820 |         return said(1, None, f"GitHub can't be read: {why}. Nothing was changed; {AUTO_MERGE_WHERE}")
          |                                                                                                     ^
    16821 |     if allows["auto_merge"]:
    16822 |         return said(0, True, None)
          |

    E501 Line too long (101 > 100)
       --> scripts/trackers/github.py:620:101
        |
    618 |             elif "not enabled" not in said:
    619 |                 why = why or said or "GitHub said nothing of the branch's required checks"
    620 |             found, said = self._read("api", f"{path}/required_pull_request_reviews", timeout=timeout)
        |                                                                                                     ^
    621 |             if isinstance(found, dict):
    622 |                 reviews = max(reviews, _count(found.get("required_approving_review_count")))
        |

    Found 3 errors.

### Call 110

Command:
    sed -n 1303,1312p scripts/land_change.py
Exit: 0
Output:
    def direct_reading(
        main: Path, cfg: dict, trunk: str, remote: str, tip: str | None, before: str | None = None
    ) -> dict | None:
        """Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
        direct` unset; never, and no role read, with it `none` (782 R1). The key and `land` are read at the remote's base tip, `tip`, when this repo
        holds it, else at the base branch here, never a change's own config or the main checkout's
        file; the role through the tracker, now, never from a cache. `before`, why nothing is offered
        in place of reading the role. Close's `--check` and run (`_direct_offer()`) and `pr-check`
        (686) read it alike."""
        held = sdlc.closing._held_here(main, tip)

### Call 111

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/land_change.py")
    s = p.read_text()
    old = """    \"\"\"Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
        direct` unset; never, and no role read, with it `none` (782 R1). The key and `land` are read at the remote's base tip, `tip`, when this repo
        holds it, else at the base branch here, never a change's own config or the main checkout's
        file; the role through the tracker, now, never from a cache. `before`, why nothing is offered
        in place of reading the role. Close's `--check` and run (`_direct_offer()`) and `pr-check`
        (686) read it alike.\"\"\""""
    new = """    \"\"\"Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
        direct` unset; never, and no role read, with it `none` (782 R1). The key and `land` are read
        at the remote's base tip, `tip`, when this repo holds it, else at the base branch here, never
        a change's own config or the main checkout's file; the role through the tracker, now, never
        from a cache. `before`, why nothing is offered in place of reading the role. Close's `--check`
        and run (`_direct_offer()`) and `pr-check` (686) read it alike.\"\"\""""
    assert old in s; p.write_text(s.replace(old, new))
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = """        return said(1, None, f"GitHub can't be read: {why}. Nothing was changed; {AUTO_MERGE_WHERE}")"""
    new = """        return said(1, None, f"GitHub can't be read: {why}. Nothing was changed: "
                        f"{AUTO_MERGE_WHERE}")  # fmt: skip"""
    assert old in s; p.write_text(s.replace(old, new))
    p = Path("scripts/trackers/github.py")
    s = p.read_text()
    old = """            found, said = self._read("api", f"{path}/required_pull_request_reviews", timeout=timeout)"""
    new = """            reviewed = f"{path}/required_pull_request_reviews"
                found, said = self._read("api", reviewed, timeout=timeout)"""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests plugins 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    All checks passed!
         |

    2 files would be reformatted, 331 files already formatted
    [This command modified 3 files you've previously read: scripts/land_change.py, scripts/trackers/github.py, scripts/sdlc.py. Call Read before editing.]

### Call 112

Command:
    uv run --group dev ruff format --diff scripts tests plugins 2>&1 | head -60
Exit: 0
Stages: 1 0
Output:
    @@ -3391,8 +3391,15 @@
         the tracker's `merge_requirements()` among them, on a protected branch where each of its
         reads runs."""
         root = _repo(tmp_path, READY + '[git]\nland = "pr"\npr_checks = ["check"]\n')
    -    fake.set(land={"rules": CHECKED, "branch": "protected", "reviews": "on",
    -                   "status_checks": {"contexts": ["check"]}}, allows={"autoMergeAllowed": False})
    +    fake.set(
    +        land={
    +            "rules": CHECKED,
    +            "branch": "protected",
    +            "reviews": "on",
    +            "status_checks": {"contexts": ["check"]},
    +        },
    +        allows={"autoMergeAllowed": False},
    +    )
         capsys.readouterr()
         sdlc.land_change.cmd_pr_check(root, setup=setup)
         calls = fake()["calls"]

    2 files would be reformatted, 331 files already formatted

### Call 113

Command:
    uv run --group dev ruff format scripts/sdlc.py tests/test_pull_request.py && uv run --group dev ruff check scripts tests && git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/land_change.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M skills/setup/drafts.md
     M skills/setup/pull-request.md
     M tests/fake_gh.py
     M tests/test_config_resolution.py
     M tests/test_feature_map.py
     M tests/test_land_direct_train.py
     M tests/test_pull_request.py
     M tests/test_readiness.py
     M tests/test_setup_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/
    [This command modified 2 files you've previously read: scripts/sdlc.py, tests/test_pull_request.py. Call Read before editing.]

### Call 114

Command:
    uv run --quiet --script scripts/sdlc.py readiness | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['complete'], [i for i in d['items'] if i['name'] in ('land','direct')])"; git grep -n -i "auto-merge\|land it directly" -- README.md plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    True [{'name': 'land', 'status': 'ok', 'detail': 'pr: changes land through pull requests on GitHub', 'required': False}, {'name': 'direct', 'status': 'ok', 'detail': 'admin: a admin or above is offered a direct landing', 'required': False}]

### Call 115

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = """item("direct", "ok", f"{floor}: a {floor} or above is offered a direct landing")"""
    new = """item("direct", "ok", f"{floor}: an account of {floor} or above may land directly")"""
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff format --check scripts/sdlc.py && uv run --quiet --script scripts/sdlc.py readiness | python3 -c "import json,sys; d=json.load(sys.stdin); print([i['detail'] for i in d['items'] if i['name']=='direct'])"; timeout 120 uv run --quiet --script scripts/sdlc.py pr-check --setup > /tmp/782-prcheck.json; echo "exit $?"; python3 -c "import json; d=json.load(open('/tmp/782-prcheck.json')); print([a for a in d['advice'] if a['name'].startswith('auto')]); print(d['pr_defaults'])"
Exit: 0
Output:
    1 file already formatted
    ['admin: an account of admin or above may land directly']
    exit 0
    [{'name': 'auto-merge', 'state': 'met'}, {'name': 'auto-merge waits on', 'state': 'met'}]
    {'direct': 'admin', 'auto_merge': {'allowed': True, 'role': 'admin', 'offer': None, 'do': None}}
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 116

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 782 2>&1 | tail -40
Exit: none (it ran in the background)
Output:
    Command running in background with ID: brup1ky29. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tas

### Call 117

Command:
    for i in $(seq 85); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/brup1ky29.output && grep -q "exit\|passed\|failed\|FAIL\|PASS" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/brup1ky29.output && break; sleep 10; done; tail -20 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/brup1ky29.output
Exit: 0
Output:
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/782-setup-applies-pull-request-defaults/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it ru

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    782-setup-applies-pull-request-defaults: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there

    [exited with code 0]

### Call 118

Command:
    grep -nE "passed|failed|remote|ruff|All checks|would be|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-782-setup-applies-pull-request-defaults/f9fb6f52-3c01-4205-a331-e748a68cc1ad/tasks/brup1ky29.output | head -20; cd <path-to-clone>/.claude/worktrees/782-setup-applies-pull-request-defaults && git log --oneline -1 && git status --short | head -3
Exit: 0
Stages: 0 0
Output:
    39:✔ Validation passed
    40:782-setup-applies-pull-request-defaults: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $4 would carry it there
    6b13a098 Close 777-three-repeated-pieces-said-once
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/PROCESS.md

