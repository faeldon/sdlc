# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ea106827-b229-448f-8fc1-bbd8b3253f91
Task: build

### Call 1

Command:
    ls .sdlc/work/794-*/ && cat .sdlc/work/794-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - In a real clone with GitHub access, run `uv run --quiet --script <path-to-clone>/scripts/sdlc.py pr-check --setup`. It reads GitHub and writes nothing. Healthy output shows `pr_defaults.auto_merge.repo` as the repo you expect, with `offer
    - Optionally, in a scratch repo you own with two GitHub remotes and auto-merge off, run `/sdlc:setup` through a `pr` answer. Healthy: the question and the preview name the repo `gh` resolves, Step 5 turns the setting on there alone, and Ste
    - `sdlc.py run-cases` for setup, if wanted. It is a paid run, and setup has no case for the clause today.

    ## Boundaries

    - **Always:** the question and the preview name the repo whenever they offer the clause, and the write goes to that repo or doesn't happen.
    - **Asks first:** nothing new. The clause rides setup's one yes, as it does today.
    - **Never:**
      - a second question, or a line added to `SKILL.md`;
      - a new `allowed-tools` rule;
      - a write to a repo the yes didn't name;
      - any GitHub setting beyond *Allow auto-merge*;
      - an offer when the name can't be read.

    ?? .sdlc/work/
    82fb5255 Close 782-setup-applies-pull-request-defaults
    cb96cea3 A yes to pull requests at setup brings direct landing for admins and working auto-merge
    89bfc118 Close 780-a-landing-names-every-edit-it-finds

### Call 2

Command:
    grep -n "auto_merge\|AUTO_MERGE\|_allows\|nameWithOwner" scripts/land_change.py scripts/sdlc.py scripts/trackers/github.py tests/fake_gh.py scripts/closing.py | head -80
Exit: 0
Stages: 0 0
Output:
    scripts/trackers/github.py:115:    "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
    scripts/trackers/github.py:126:AUTO_MERGE = (
    scripts/trackers/github.py:271:        "auto_merge": auto == "REBASE",
    scripts/trackers/github.py:450:        mergeable, behind, auto_merge, why}`, `check_runs` each check's word by its name
    scripts/trackers/github.py:455:        whether the branch must be updated before it can merge, and `auto_merge` is on only by
    scripts/trackers/github.py:456:        rebase. With `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge,
    scripts/trackers/github.py:460:            return self._allows()
    scripts/trackers/github.py:490:    def _allows(self) -> dict:
    scripts/trackers/github.py:559:    def allow_auto_merge(self, timeout: float) -> dict:
    scripts/trackers/github.py:565:                "api", "-X", "PATCH", "repos/{owner}/{repo}", "-F", "allow_auto_merge=true",
    scripts/trackers/github.py:686:        pushed commit `change["sha"]`: `{number, url, auto_merge, why, error}`. `why` is
    scripts/trackers/github.py:691:        out = {"number": None, "url": None, "auto_merge": False, "why": None, "error": None}
    scripts/trackers/github.py:733:        on, why = self._auto_merge(pr, change["sha"])
    scripts/trackers/github.py:734:        return {**out, "number": pr["number"], "url": pr["url"], "auto_merge": on, "why": why}
    scripts/trackers/github.py:736:    def _auto_merge(self, pr: dict, head: str) -> tuple[bool, str | None]:
    scripts/trackers/github.py:744:                        "-f", f"query={AUTO_MERGE}")  # fmt: skip
    scripts/trackers/github.py:759:        url, author, title, body, state, base, head, draft, auto_merge}`, `head` its tip's commit,
    scripts/trackers/github.py:781:                "auto_merge": bool(pr.get("autoMergeRequest")),
    tests/fake_gh.py:365:        if st.get("patch") != "ignored" and "allow_auto_merge=true" in args:
    tests/fake_gh.py:367:        done(out=json.dumps({"allow_auto_merge": st.get("allows", {}).get("autoMergeAllowed")}))

### Call 3

Command:
    sed -n 100,135p scripts/trackers/github.py && sed -n 440,600p scripts/trackers/github.py
Exit: 0
Output:
            GitHub shows only to an admin; None, with why, when neither settles it."""
            rules, said = self._read("api", f"{repo}/rules/branches/{branch}", timeout=timeout)
            ruled = isinstance(rules, list)
            if ruled and any(isinstance(r, dict) and r.get("type") == "pull_request" for r in rules):
                return True, None
            unread = None if ruled else said or "GitHub listed no rules for the branch"
            if protected is None:
                return None, unread or "the branch's protection couldn't be read"
            if protected:
                path = f"{repo}/branches/{branch}/protection/required_pull_request_reviews"
                reviews, said = self._read("api", path, timeout=timeout)
                if reviews is not None:
                    return True, None
                if "not enabled" not in said:
                    return None, said or "GitHub said nothing of the branch's reviews"
            return (False, None) if ruled else (None, unread)

        def merge_requirements(self, base: str, timeout: float) -> dict:
            """What GitHub requires before a pull request merges into `base`: `{checks, reviews, whole,
            why}`. `checks` are the required checks by name (708 R12), by a ruleset's

### Call 4

Command:
    sed -n 1925,1970p scripts/land_change.py && sed -n 16800,16880p scripts/sdlc.py && grep -n "allow-auto-merge\|allow_auto_merge" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
        return cmd_allow_auto_merge(root)


    def _classify(
        default: list[tuple[str, str]], host: list[tuple[str, str]], base: dict[str, str] | None
    ) -> list[dict]:
        """Each block of a host doc against its default, by key: what the plugin changed (`added`,
        `refreshed`, `removed`), what the host did (`own`, `edited`, `host-removed`), both (`conflict`),
        or neither (`current`). With no base, only `current`, `added`, `own` and `differs`."""
        d, h = dict(default), dict(host)
        out = []
        for key in dict.fromkeys([k for k, _ in default] + [k for k, _ in host]):
            dt, ht = d.get(key), h.get(key)
    16812:AUTO_MERGE_TIMEOUT = 15.0  # seconds each of `allow-auto-merge`'s calls to GitHub may take
    16820:def cmd_allow_auto_merge(root: Path) -> int:
    16825:    Otherwise one write, through the tracker's `allow_auto_merge()`, and the setting read back:
    16852:    made = found.allow_auto_merge(AUTO_MERGE_TIMEOUT)
    16863:    "allow-auto-merge",
    16867:def cli_allow_auto_merge(root: Path, home: Path, args) -> int:
    16868:    return cmd_allow_auto_merge(root)

### Call 5

Command:
    sed -n 1,60p tests/fake_gh.py; grep -n "graphql\|allows\|ALLOWS\|autoMergeAllowed\|PATCH\|patch\|repos/" tests/fake_gh.py | head -60
Exit: 0
Stages: 0 0
Output:
    107:def stand_in(monkeypatch, script, copies) -> None:
    110:    `_tracker_module` wrapped, through `monkeypatch`, so a module it loads, now or later, is
    114:        monkeypatch.setattr(
    115:            copy, "_tracker_module", _loader(monkeypatch, script, copy._tracker_module)
    119:def _loader(monkeypatch, script, load):
    125:            monkeypatch.setattr(tracker, "_gh", in_process_gh(mod, own, script))
    334:    if args[:2] == ["api", "graphql"]:
    335:        # What the repo allows (527), and auto-merge turned on, each as GitHub answers it.
    337:        if "autoMergeAllowed" in asked:
    344:                       "mergeCommitAllowed": False, "autoMergeAllowed": True,
    346:            done(out=json.dumps({"data": {"repository": {**allowed, **st.get("allows", {})}}}))
    359:    if args[:4] == ["api", "-X", "PATCH", "repos/{owner}/{repo}"]:
    360:        # A repo setting changed (782 R8): `patch` in the state `refused` as GitHub refuses one
    362:        if st.get("patch") == "refused":
    365:        if st.get("patch") != "ignored" and "allow_auto_merge=true" in args:
    366:            st.setdefault("allows", {})["autoMergeAllowed"] = True
    367:        done(out=json.dumps({"allow_auto_merge": st.get("allows", {}).get("autoMergeAllowed")}))
    372:        owner, name, _, number, _ = asked.split("?")[0].removeprefix("repos/").split("/")
    407:    if args[0] == "api" and any(a.startswith("repos/") and "/issues/comments?" in a for a in args):
    423:                    "issue_url": f"https://api.github.com/repos/o/r/issues/{i['number']}",

### Call 6

Command:
    sed -n 325,380p tests/fake_gh.py; grep -rn "nameWithOwner" tests scripts | head
Exit: 0
Stages: 1 0
Output:
            # below admin, `ignored` taken and not applied; else each `-F key=true` set.
            if st.get("patch") == "refused":
                warn("gh: Must have admin rights to Repository. (HTTP 403)")
                done(1)
            if st.get("patch") != "ignored" and "allow_auto_merge=true" in args:
                st.setdefault("allows", {})["autoMergeAllowed"] = True
            done(out=json.dumps({"allow_auto_merge": st.get("allows", {}).get("autoMergeAllowed")}))
        asked = next((a for a in args if a.split("?")[0].endswith("/reviews")), None)
        if args[0] == "api" and asked:
            # A pull request's reviews (537): each a line, as the tracker's `--jq` leaves it; or one
            # posted, kept with the JSON it was sent as. `review-sent` posts it and loses the answer.
            owner, name, _, number, _ = asked.split("?")[0].removeprefix("repos/").split("/")
            page = f"https://github.com/{owner}/{name}/pull/{number}"
            one = next(p for p in st["prs"] if p["url"] == page)
            held = one.setdefault("reviews", [])
            if "--input" not in args:  # a read
                if pr_fails("reviewed"):
                    done(1)
                done(
                    out="\n".join(json.dumps({k: r[k] for k in ("user", "body", "url")}) for r in held)

### Call 7

Command:
    grep -n "def test_proposal_of_none_says_what_the_repo_allows\|def test_allow_auto_merge\|def test_pr_check_for_setup_says_what_a_pr_answer_brings\|def test_first_setup_is_offered" tests/*.py
Exit: 0
Output:
    tests/test_feature_map.py:466:def test_allow_auto_merge_is_on_the_feature_map() -> None:
    tests/test_pull_request.py:475:def test_proposal_of_none_says_what_the_repo_allows(tmp_path, fake, monkeypatch) -> None:
    tests/test_pull_request.py:3674:def test_pr_check_for_setup_says_what_a_pr_answer_brings(
    tests/test_pull_request.py:3731:def test_allow_auto_merge_turns_the_setting_on_with_one_call(tmp_path, fake, remote, capsys):
    tests/test_pull_request.py:3744:def test_allow_auto_merge_already_on_writes_nothing(tmp_path, fake, remote, capsys) -> None:
    tests/test_pull_request.py:3752:def test_allow_auto_merge_refuses(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:

### Call 8

Command:
    sed -n 460,510p tests/test_pull_request.py; sed -n 3640,3800p tests/test_pull_request.py
Exit: 0
Output:
        said = {"local": "github", "unread": "boom", "maintain": "Allow auto-merge",
                "refused": "Must have admin rights", "ignored": "off"}[case]  # fmt: skip
        assert said in out["why"], out
        if case == "maintain":
            assert "settings on GitHub" in out["why"] and "maintain" in out["why"], out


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

### Call 9

Command:
    git grep -n "allow-auto-merge\|allow_auto_merge\|AUTO_MERGE_OFFER\|auto_merge.offer\|auto_merge\.\|the whole repo" -- ':!tests/test_pull_request.py' | grep -v "^scripts/trackers/github.py:\(7\|6\)" | head -50
Exit: 0
Stages: 0 0 0
Output:
    skills/setup/drafts.md:129:- **Scans** (`commands.scan`): what looks for drift across the whole repo. `/sdlc:health`
    skills/setup/drafts.md:186:  with a comment saying it was asked at setup, and Step 4's `<commit>` carries `auto_merge.offer`
    skills/setup/drafts.md:282:With a `direct` line drafted and `pr_defaults`' `auto_merge.offer` not null:
    skills/setup/drafts.md:285:  setting on GitHub at once, for the whole repo, and that git can't undo it: it is turned off in
    skills/setup/drafts.md:291:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
    skills/setup/drafts.md:297:  or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`).
    tests/fake_gh.py:365:        if st.get("patch") != "ignored" and "allow_auto_merge=true" in args:
    tests/fake_gh.py:367:        done(out=json.dumps({"allow_auto_merge": st.get("allows", {}).get("autoMergeAllowed")}))
    tests/impact_gate.py:36:# A test that listed this many of the repo's directories reads the whole repo, as one that listed
    tests/prompts/patch-mend-built.txt:1:Your report names no `- BUILT:` line for D1, answers this patch round was given, so the script can't tell they were built: it reads only a line that starts with `- BUILT: D<n>`, never one inside a code f
    tests/prompts/reask-builder.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Your report for round 1, .sdlc/work/008-reopen-drafts/build/round-1.md, won't read even after you were asked once to give it again, so you are
    tests/test_feature_map.py:466:def test_allow_auto_merge_is_on_the_feature_map() -> None:
    tests/test_feature_map.py:469:    assert "allow-auto-merge" in entries
    tests/test_feature_map.py:470:    assert "/sdlc:setup" in entries["allow-auto-merge"]
    tests/test_patch_round.py:1385:    part, naming each missing id and asking for the whole report again with a `- BUILT: D<n>:`
    tests/test_skills.py:1057:# What may never run `allow-auto-merge` (782 R9): every skill but setup, the hook, close, the
    tests/test_skills.py:1070:    """782 R9: `allow-auto-merge` writes on GitHub, so it is in neither `READ_ONLY` nor
    tests/test_skills.py:1072:    the tracker's `allow_auto_merge()`."""
    tests/test_skills.py:1073:    name = "allow-auto-merge"
    tests/test_skills.py:1082:        if re.search(r"allow-auto-merge|allow_auto_merge\(", p.read_text(encoding="utf-8"))

### Call 10

Command:
    sed -n 90,100p skills/setup/drafts.md; sed -n 180,190p skills/setup/drafts.md; sed -n 275,300p skills/setup/drafts.md; sed -n 700,716p docs/REFERENCE.md; sed -n 690,720p docs/CONTRIBUTING.md; sed -n 105,120p skills/setup/SKILL.md; sed -n 1055,1090p tests/test_skills.py
Exit: 0
Output:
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
            if re.search(r"allow-auto-merge|allow_auto_merge\(", p.read_text(encoding="utf-8"))
        ]
        assert callers == [], callers
        assert len(files) > len(SKILLS) and (FACTORY / "scripts" / "factory.py") in files


    def test_only_the_named_steps_push() -> None:
        """The production gate: no skill pushes, and the script pushes in two functions. `_push()`,
        never forced, is called by publish behind its own approval, and by close and release only when

### Call 11

Command:
    grep -n "_pr_defaults\|allows = \|allows=" scripts/land_change.py scripts/closing.py | head; grep -n "def _remote_of" -A25 scripts/*.py | head -40
Exit: 0
Stages: 1 0
Output:
    scripts/land_change.py:1946:def _pr_defaults(found, allows: dict, github: bool) -> dict:
    scripts/land_change.py:1977:    `pr` answer brings (`_pr_defaults()`, 782 R7), the one part that reads the role. With no
    scripts/land_change.py:1991:    allows = found.proposal(None) if opens and not away else {}
    scripts/land_change.py:2064:                   "pr_defaults": _pr_defaults(found, allows, target == "github")}  # fmt: skip
    scripts/closing.py:2795:    allows = sdlc.tracker(c.main, c.cfg).proposal(None)

### Call 12

Command:
    grep -rn "_remote_of" scripts | head -5; grep -rn "def _remote_of" -A20 scripts | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/trackers/github.py-796-        """The remote of this checkout that fetches from `repo` (`owner/name`) on GitHub: one whose
    scripts/trackers/github.py-797-        URL says github.com, else one whose host is an SSH alias of it."""
    scripts/trackers/github.py-798-        fetched = [(name, url) for name, url, way in self._remotes() if way == "fetch"]
    scripts/trackers/github.py-799-        for read in (self._named_repo, self._alias_repo):
    scripts/trackers/github.py-800-            for name, url in fetched:
    scripts/trackers/github.py-801-                if (read(url) or "").lower() == repo.lower():
    scripts/trackers/github.py-802-                    return name
    scripts/trackers/github.py-803-        return None
    scripts/trackers/github.py-804-
    scripts/trackers/github.py-805-    def _named_repo(self, url: str) -> str | None:
    scripts/trackers/github.py-806-        """The `owner/name` of a remote whose URL says github.com, else None."""
    scripts/trackers/github.py-807-        m = GITHUB_URL_RE.search(url)
    scripts/trackers/github.py-808-        return m["repo"] if m else None
    scripts/trackers/github.py-809-
    scripts/trackers/github.py-810-    def _alias_repo(self, url: str) -> str | None:
    scripts/trackers/github.py-811-        """The `owner/name` of a remote whose host is an SSH alias of GitHub's, else None."""
    scripts/trackers/github.py-812-        m = re.fullmatch(REPO_PATH, self._alias_path(url) or "")
    scripts/trackers/github.py-813-        return m["repo"] if m else None
    scripts/trackers/github.py-814-
    scripts/trackers/github.py-815-    def issues_url(self, url: str) -> str | None:

### Call 13

Command:
    grep -n "sdlc.main(\[" tests/test_pull_request.py | head -5; grep -n "^def main" -A15 scripts/sdlc.py | head -30; grep -n "def _for_setup" -A10 tests/test_pull_request.py; grep -n "REPO_RE\|OWNER_RE\|owner/name" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    18625-    # Before parsing: the change's own script may take a flag this copy doesn't know.
    18626-    root = repo_root() if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS else None
    18627-    if root is not None and (own := _own_script(root)):
    18628-        code = _run_own(own, sys.argv[1:])
    18629-        if code is not None:
    18630-            return code
    18631-    args = ap.parse_args()
    18632-    root = root or repo_root()
    3602:def _for_setup(root: Path, capsys) -> tuple[int, dict, dict]:
    3603-    capsys.readouterr()
    3604-    code = sdlc.land_change.cmd_pr_check(root, setup=True)
    3605-    out = json.loads(capsys.readouterr().out)
    3606-    return code, out, {p["name"]: p for p in out["prerequisites"]}
    3607-
    3608-
    3609-def _untouched(root: Path, remote: Path, fake) -> tuple:
    3610-    return _refs(root), _refs(remote), _git(root, "status", "--porcelain", "--ignored"), fake()[
    3611-        "prs"], fake()["issues"]  # fmt: skip
    3612-
    12304:    """The `owner/name` the move's issues go on, by the remote's URL, as the tracker reads one."""

### Call 14

Command:
    grep -rn "_parser(\|COMMANDS\[" tests/*.py | head -8; grep -n "^REPO_PATH\|^GITHUB_URL_RE" -A3 scripts/trackers/github.py
Exit: 0
Output:
    tests/test_autopilot.py:530:    assert ap.TRAIN_COMMANDS["eject"] == ("train", "--eject", "{num}")
    tests/test_autopilot.py:4992:    args = factory._parser("test", True).parse_args(["autopilot", "--resume"])
    tests/test_autopilot.py:4995:        factory._parser("test", True).parse_args(["autopilot", "--resume", "--run"])
    tests/test_base_pull.py:376:    args = sdlc._parser("", True).parse_args(["pull-base"])
    tests/test_base_pull.py:377:    code = sdlc.COMMANDS["pull-base"].run(root, sdlc.main_root(root), args)
    tests/test_base_pull.py:865:    line, shown = COMMANDS[which]
    tests/test_deploy_lifecycle.py:205:    assert sdlc.cli_status(root, root, sdlc._parser("", True).parse_args(["status"])) == 0
    tests/test_deploy.py:370:    about = sdlc.COMMANDS["deployed"].about
    97:REPO_PATH = r"(?P<repo>[^/\s]+/[^/\s]+?)(?:\.git)?/?"
    98:GITHUB_URL_RE = re.compile(rf"(?<![\w-])github\.com(?::\d+)?[:/]+{REPO_PATH}\Z", re.I)
    99-# The hosts an alias's `ssh -G` hostname may name to be GitHub's: its own, and its port-443 one.
    100-GITHUB_SSH_HOSTS = ("github.com", "ssh.github.com")
    101-

### Call 15

Command:
    grep -n "def ran\|\"calls\"\|'calls'" tests/fake_gh.py tests/conftest.py | head; grep -n "AUTO_MERGE_WHERE\|OFFER\|_allow(" tests/*.py | grep -v "^tests/test_pull_request.py:36[4-9][0-9]\|^tests/test_pull_request.py:37" | head
Exit: 0
Stages: 0 0 0
Output:
    tests/fake_gh.py:191:    st = _load(path) if os.path.exists(path) else {"issues": [], "calls": []}
    tests/fake_gh.py:192:    st["calls"].append(args)
    tests/conftest.py:499:        else {"issues": [], "calls": []}
    tests/test_factory_decisions.py:3295:OFFERED_NIT = "2026-12-10-2"
    tests/test_factory_decisions.py:3314:        + _nit_entry(OFFERED_NIT, "The readme has no title", "README.md") + "\n"
    tests/test_factory_decisions.py:3344:        "spec", "nits", nits=f'{OFFERED_NIT} "The readme has no title" (S low, docs; README.md)'
    tests/test_factory_decisions.py:3358:    slug_holding(monkeypatch, OFFERED_NIT)
    tests/test_factory_decisions.py:3364:    assert "These open nits" not in prompt and OFFERED_NIT not in unpathed(prompt)
    tests/test_factory_depth.py:588:OFFERED = "(yes / yes, on Fable / show the details / change the reviewers or rounds)"
    tests/test_factory_depth.py:656:        assert out["question"].endswith(OFFERED), out["question"]
    tests/test_factory_seed.py:1983:OFFER_REGISTER = "\n".join([
    tests/test_factory_seed.py:2006:    (root / ".sdlc" / "work" / "inbox.md").write_text(OFFER_REGISTER, encoding="utf-8")
    tests/test_land_direct_train.py:362:OFFER = {"floor": "write", "role": "admin", "offered": True, "why": None}

### Call 16

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py")
    s = p.read_text()
    old = '''    fake.set(allows={"squashMergeAllowed": True})
        out = _tracker(tmp_path).proposal(None)
        allows = {"rebase": True, "squash": True, "merge": False, "auto_merge": True,
                  "delete_branch": True}  # fmt: skip
        assert out == {**allows, "signed_in": True, "why": None}
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "settings")
            out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and out["signed_in"] is None and "boom" in out["why"]
        monkeypatch.setenv("FAKE_GH_SIGNED_OUT", "1")
        out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and out["signed_in"] is False and "gh auth login" in out["why"]
    '''
    new = '''    fake.set(allows={"squashMergeAllowed": True})
        before = len(fake()["calls"])
        out = _tracker(tmp_path).proposal(None)
        allows = {"rebase": True, "squash": True, "merge": False, "auto_merge": True,
                  "delete_branch": True}  # fmt: skip
        assert out == {**allows, "repo": REPO_NAME, "signed_in": True, "why": None}
        assert len(fake()["calls"]) - before == 1, "794 R1: the name comes in the same reading"
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "settings")
            out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and out["signed_in"] is None and "boom" in out["why"]
        assert out["repo"] is None, out
        monkeypatch.setenv("FAKE_GH_SIGNED_OUT", "1")
        out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and out["signed_in"] is False and "gh auth login" in out["why"]
        assert out["repo"] is None, out
    '''
    assert old in s; s = s.replace(old, new)
    s = s.replace('''def test_proposal_of_none_says_what_the_repo_allows(''', '''# The repo the fake's settings are read from, as GitHub names it (794 R1).
    REPO_NAME = "acme/reopen-drafts"


    def test_proposal_of_none_says_what_the_repo_allows(''')

    old = '''OFFER = 'and turn on "Allow auto-merge" in the repo\\'s settings on GitHub'
    '''
    new = '''OFFER = f'and turn on "Allow auto-merge" in {REPO_NAME}\\'s settings on GitHub'
    '''
    assert old in s; s = s.replace(old, new)

    old = '''    auto = said["auto_merge"]
        assert auto["allowed"] is allowed and auto["offer"] == (OFFER if offered else None), auto
        assert auto["role"] == (None if role == "fail" else role.lower()), auto
    '''
    new = '''    auto = said["auto_merge"]
        assert auto["allowed"] is allowed and auto["offer"] == (OFFER if offered else None), auto
        assert auto["role"] == (None if role == "fail" else role.lower()), auto
        assert auto["repo"] == REPO_NAME, auto
        if offered:
            assert REPO_NAME in auto["preview"] and "git can't undo" in auto["preview"], auto
        else:
            assert auto["preview"] is None, auto
    '''
    assert old in s; s = s.replace(old, new)

    old = '''def test_a_first_setup_is_offered_auto_merge_on_the_tracker_it_assumes('''
    new = '''def test_no_clause_is_offered_without_the_repo_s_name(tmp_path, fake, remote, capsys) -> None:
        """794 R3: off, with an admin's account, but GitHub gave no name: no clause and no preview;
        `do` says the name couldn't be read, and where a person turns the setting on."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": False, "nameWithOwner": None}, role="ADMIN")
        auto = _for_setup(root, capsys)[1]["pr_defaults"]["auto_merge"]
        assert auto["offer"] is None and auto["preview"] is None and auto["repo"] is None, auto
        assert sdlc.AUTO_MERGE_WHERE in auto["do"] and "name couldn't be read" in auto["do"], auto


    def test_a_first_setup_is_offered_auto_merge_on_the_tracker_it_assumes('''
    assert old in s; s = s.replace(old, new)

    old = '''def _allow(root: Path, capsys) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.cmd_allow_auto_merge(root)
        return code, json.loads(capsys.readouterr().out)


    PATCH = ["api", "-X", "PATCH", "repos/{owner}/{repo}", "-F", "allow_auto_merge=true"]
    '''
    new = '''def _allow(root: Path, capsys, repo: str = REPO_NAME) -> tuple[int, dict]:
        capsys.readouterr()
        code = sdlc.cmd_allow_auto_merge(root, repo)
        return code, json.loads(capsys.readouterr().out)


    PATCH = ["api", "-X", "PATCH", f"repos/{REPO_NAME}", "-F", "allow_auto_merge=true"]
    '''
    assert old in s; s = s.replace(old, new)

    old = '''def test_pr_check_s_base_branch_the_remote_lacks('''
    new = '''def test_allow_auto_merge_needs_the_repo_named(tmp_path, fake) -> None:
        """794 R4: without `--repo`, argparse refuses before anything runs."""
        before = len(fake()["calls"])
        with pytest.raises(SystemExit):
            sdlc._parser("", True).parse_args(["allow-auto-merge"])
        args = sdlc._parser("", True).parse_args(["allow-auto-merge", "--repo", REPO_NAME])
        assert args.repo == REPO_NAME and len(fake()["calls"]) == before


    @pytest.mark.parametrize("repo", ["a/b/c", "../x", "x", "", "x/..", "-x/y", "x/y z"])
    def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(
        tmp_path, fake, remote, capsys, repo
    ) -> None:
        """794 R4: a `--repo` not shaped `owner/name` is refused, exit 1 with `why`, before any call
        to GitHub."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": False}, role="ADMIN")
        before = len(fake()["calls"])
        code, out = _allow(root, capsys, repo)
        assert code == 1 and out["changed"] is False and "owner/name" in out["why"], out
        assert len(fake()["calls"]) == before, fake()["calls"][before:]


    @pytest.mark.parametrize("allowed", [False, True])
    def test_allow_auto_merge_refuses_another_repo_than_the_one_named(
        tmp_path, fake, remote, capsys, allowed
    ) -> None:
        """794 R5: `gh` resolves another repo than the yes named: exit 1, no write, both named with
        where a person turns it on, even where that one's setting is on already."""
        root = _repo(tmp_path, READY)
        fake.set(allows={"autoMergeAllowed": allowed, "nameWithOwner": "other/fork"}, role="ADMIN")
        code, out = _allow(root, capsys)
        assert code == 1 and out["changed"] is False and not _patches(fake), out
        assert REPO_NAME in out["why"] and "other/fork" in out["why"], out
        assert sdlc.AUTO_MERGE_WHERE in out["why"], out
        code, out = _allow(root, capsys, "Other/Fork")
        assert code == 0 and out["on"] is True, "compared case-insensitively"


    def test_pr_check_s_base_branch_the_remote_lacks('''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge or pr_check_for_setup or first_setup_is_offered or proposal_of_none or without_the_repo" 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_pull_request.py::test_no_clause_is_offered_without_the_repo_s_name
    FAILED tests/test_pull_request.py::test_a_first_setup_is_offered_auto_merge_on_the_tracker_it_assumes
    FAILED tests/test_pull_request.py::test_allow_auto_merge_turns_the_setting_on_with_one_call
    FAILED tests/test_pull_request.py::test_allow_auto_merge_already_on_writes_nothing
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[local] - Typ...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[unread] - Ty...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[maintain] - ...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[refused] - T...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses[ignored] - T...
    FAILED tests/test_pull_request.py::test_allow_auto_merge_needs_the_repo_named
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[a/b/c]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[../x]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[x]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[x/..]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[-x/y]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_a_name_not_owner_slash_repo[x/y z]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_another_repo_than_the_one_named[False]
    FAILED tests/test_pull_request.py::test_allow_auto_merge_refuses_another_repo_than_the_one_named[True]
    24 failed, 1 passed, 566 deselected in 4.15s

### Call 17

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_pull_request.py"); s = p.read_text()
    s = s.replace('["a/b/c", "../x", "x", "", "x/..", "-x/y", "x/y z"]', '["a/b/c", "../x", "x", "", "x/..", "x/y z"]')
    p.write_text(s)
    p = Path("tests/fake_gh.py"); s = p.read_text()
    old = '''            allowed = {"rebaseMergeAllowed": True, "squashMergeAllowed": False,
                           "mergeCommitAllowed": False, "autoMergeAllowed": True,
                           "deleteBranchOnMerge": True}  # fmt: skip'''
    new = '''            allowed = {"rebaseMergeAllowed": True, "squashMergeAllowed": False,
                           "mergeCommitAllowed": False, "autoMergeAllowed": True,
                           "deleteBranchOnMerge": True, "nameWithOwner": "acme/reopen-drafts"}  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''    if args[:4] == ["api", "-X", "PATCH", "repos/{owner}/{repo}"]:
            # A repo setting changed (782 R8): `patch` in the state `refused` as GitHub refuses one
            # below admin, `ignored` taken and not applied; else each `-F key=true` set.'''
    new = '''    if args[:3] == ["api", "-X", "PATCH"] and args[3].startswith("repos/"):
            # A repo setting changed (782 R8), on the repo the path names (794 R6): `patch` in the
            # state `refused` as GitHub refuses one below admin, `ignored` taken and not applied; else
            # each `-F key=true` set.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "def _gh\b\|def _gh(" -A12 scripts/trackers/github.py | head -20
Exit: 0
Stages: 0 0
Output:
    330:    def _gh(
    331-        self, *args: str, stdin: str | None = None, timeout: float | None = None
    332-    ) -> subprocess.CompletedProcess:
    333-        """Run `gh` with `stdin` as its input, its output read back as `str`. The input goes as
    334-        bytes: a text-mode stdin on Windows writes each `\\n` as `\\r\\n`, which would turn a
    335-        filer's own `\\r\\n` (`adopt()`) into `\\r\\r\\n`. The output is decoded as text mode
    336-        would, a `\\r\\n` or a lone `\\r` read as `\\n`, so no caller sees a difference."""
    337-        ran = subprocess.run(
    338-            ["gh", *args],
    339-            cwd=self.home,
    340-            capture_output=True,
    341-            input=None if stdin is None else stdin.encode("utf-8"),
    342-            timeout=timeout,

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py"); s = p.read_text()
    old = '''ALLOWS_QUERY = (
        "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
        + " ".join(ALLOWS.values())
        + " } }"
    )'''
    new = '''ALLOWS_QUERY = (
        "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
        + " ".join(ALLOWS.values())
        + " nameWithOwner } }"
    )'''
    assert old in s; s = s.replace(old, new)
    old = '''        rebase. With `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge,
            delete_branch, signed_in, why}`, each None when it can't be read; `delete_branch` is
            whether GitHub deletes a merged branch itself."""'''
    new = '''        rebase. With `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge,
            delete_branch, repo, signed_in, why}`, each None when it can't be read; `delete_branch` is
            whether GitHub deletes a merged branch itself, and `repo` the `owner/name` of the repo
            those settings are of, read in the same query (794 R1)."""'''
    assert old in s; s = s.replace(old, new)
    old = '''            allows = {key: repo[name] for key, name in ALLOWS.items()}
                return {**allows, "signed_in": True, "why": None}
            except (ValueError, KeyError, TypeError):
                why = seen.stderr.strip() or "GitHub didn't say what the repo allows"
                # `gh` asks for a sign-in by exit 4, or in its answer to a token GitHub refused.
                out = seen.returncode == 4 or "gh auth login" in why
                return {**dict.fromkeys(ALLOWS), "signed_in": False if out else None, "why": why}'''
    new = '''            allows = {key: repo[name] for key, name in ALLOWS.items()}
                named = repo.get("nameWithOwner")
                named = named if isinstance(named, str) and named else None
                return {**allows, "repo": named, "signed_in": True, "why": None}
            except (ValueError, KeyError, TypeError, AttributeError):
                why = seen.stderr.strip() or "GitHub didn't say what the repo allows"
                # `gh` asks for a sign-in by exit 4, or in its answer to a token GitHub refused.
                out = seen.returncode == 4 or "gh auth login" in why
                return {**dict.fromkeys(ALLOWS), "repo": None, "signed_in": False if out else None,
                        "why": why}  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    old = '''    def allow_auto_merge(self, timeout: float) -> dict:
            """Turn on the repo's "Allow auto-merge" (782 R8): `{why}`, None when GitHub took it,
            else its words, from one `gh api -X PATCH` given `timeout` seconds. The one call here
            that changes a repo's settings, made only by `sdlc.py allow-auto-merge`."""
            try:
                out = self._gh(
                    "api", "-X", "PATCH", "repos/{owner}/{repo}", "-F", "allow_auto_merge=true",
                    timeout=timeout,
                )  # fmt: skip'''
    new = '''    def allow_auto_merge(self, repo: str, timeout: float) -> dict:
            """Turn on "Allow auto-merge" in `repo`, `owner/name` (782 R8, 794 R6): `{why}`, None
            when GitHub took it, else its words, from one `gh api -X PATCH` given `timeout` seconds,
            to that repo alone, never the one `gh` would resolve. The one call here that changes a
            repo's settings, made only by `sdlc.py allow-auto-merge`."""
            try:
                out = self._gh(
                    "api", "-X", "PATCH", f"repos/{repo}", "-F", "allow_auto_merge=true",
                    timeout=timeout,
                )  # fmt: skip'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    sed -n 15,25p scripts/trackers/github.py
Exit: 0
Output:
    `reviewed()`, for `scripts/pull_review.py`), and, for the retrospective, every issue comment
    edited since a time (`register_history()`) and the changes dropped through a pull request, each a
    closed `stage: dropped` issue (`dropped_issues()`), and, for setup's landing question, whether the
    base branch requires pull requests, who owns the repo and who commits to it (`land_facts()`),
    and, for close's direct landing (682), the signed-in account's role on the repo (`permission()`),
    reads alone; and, for setup alone, turns on the repo's "Allow auto-merge" (`allow_auto_merge()`,
    782), the one repo setting it changes. It never
    imports `sdlc.py` and never reads `work/` or `.sdlc/`: what it needs crosses as a `change` dict.
    Only the stdlib and the script's PEP 723 dependencies are available here.
    """

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/trackers/github.py"); s = p.read_text()
    s = s.replace("except (ValueError, KeyError, TypeError, AttributeError):", "except (ValueError, KeyError, TypeError):")
    old = '''reads alone; and, for setup alone, turns on the repo's "Allow auto-merge" (`allow_auto_merge()`,
    782), the one repo setting it changes. It never'''
    new = '''reads alone; and, for setup alone, turns on "Allow auto-merge" in the repo setup's yes named
    (`allow_auto_merge()`, 782, 794), the one repo setting it changes. It never'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/land_change.py"); s = p.read_text()
    old = '''# What a `pr` answer at setup brings (782 R7): the `[git] direct` it writes, and the clause setup's
    # question carries where it would turn auto-merge on.
    PR_DEFAULT_DIRECT = "admin"
    AUTO_MERGE_OFFER = 'and turn on "Allow auto-merge" in the repo\\'s settings on GitHub'


    def _pr_defaults(found, allows: dict, github: bool) -> dict:
        """`pr-check --setup`'s `pr_defaults` (782 R7): the `direct` a `pr` answer writes, and
        `auto_merge`, `{allowed, role, offer, do}`. The role is read once, through the tracker's
        `permission()`, on GitHub's tracker (`github`, assumed so on a first setup) where it can run;
        `offer`, the clause for setup's question, only there, with the setting off and an admin's
        account;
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
        return {"direct": PR_DEFAULT_DIRECT, "auto_merge": auto}'''
    new = '''# What a `pr` answer at setup brings (782 R7): the `[git] direct` it writes, and the clause setup's
    # question carries where it would turn auto-merge on, with its yes options' preview, each naming
    # the repo (794 R2).
    PR_DEFAULT_DIRECT = "admin"
    AUTO_MERGE_OFFER = 'and turn on "Allow auto-merge" in {repo}\\'s settings on GitHub'
    AUTO_MERGE_PREVIEW = (
        'Turns on "Allow auto-merge" on GitHub at once, for the whole of {repo}, and git can\\'t undo '
        "it: it is turned off in {repo}'s settings on GitHub (Settings, General, Pull Requests)."
    )


    def _pr_defaults(found, allows: dict, github: bool) -> dict:
        """`pr-check --setup`'s `pr_defaults` (782 R7): the `direct` a `pr` answer writes, and
        `auto_merge`, `{allowed, role, repo, offer, preview, do}`. The role is read once, through the
        tracker's `permission()`, on GitHub's tracker (`github`, assumed so on a first setup) where it
        can run; `repo` is the `owner/name` whose settings `allows` read; `offer`, the clause for
        setup's question, and `preview`, its yes options' preview, both naming `repo`, only there,
        with the setting off, an admin's account and the name read (794 R2, R3);
        else, with the setting not on, `do`: what to turn on, where, and that an admin can, or that
        the name couldn't be read."""
        allowed, repo = allows.get("auto_merge"), allows.get("repo")
        role = None
        if github and hasattr(found, "permission") and not found.unavailable():
            read = found.permission(ROLE_TIMEOUT)
            role = read["role"] if read["role"] in sdlc.ROLES else None
        able = allowed is False and github and role == "admin"
        offer = AUTO_MERGE_OFFER.format(repo=repo) if able and repo else None
        preview = AUTO_MERGE_PREVIEW.format(repo=repo) if offer else None
        do = None
        if allowed is not True and offer is None:
            who = f"this account is {role}" if role else "this account's role couldn't be read"
            why = ("GitHub gave the settings but the repo's name couldn't be read, so setup offers "
                   "no change to it" if able else f"an admin of the repo can, and {who}")  # fmt: skip
            do = f"{sdlc.AUTO_MERGE_WHERE}, so close's pull requests merge once they may: {why}"
        auto = {"allowed": allowed, "role": role, "repo": repo, "offer": offer, "preview": preview,
                "do": do}  # fmt: skip
        return {"direct": PR_DEFAULT_DIRECT, "auto_merge": auto}'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check_for_setup or first_setup_is_offered or proposal_of_none or without_the_repo" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 582 deselected in 1.90s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    old = '''def cmd_allow_auto_merge(root: Path) -> int:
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
            return said(1, None, f"GitHub can't be read: {why}. Nothing was changed: "
                        f"{AUTO_MERGE_WHERE}")  # fmt: skip
        if allows["auto_merge"]:'''
    new = '''# A repo on GitHub as `allow-auto-merge --repo` takes it (794 R4): an owner, then a name that is
    # neither `.` nor `..`.
    GITHUB_REPO_RE = re.compile(r"[A-Za-z0-9-]+/(?!\\.\\.?\\Z)[A-Za-z0-9._-]+")


    def cmd_allow_auto_merge(root: Path, repo: str) -> int:
        """Turn on GitHub's "Allow auto-merge" in `repo`, `owner/name` (782 R8, 794 R4 to R6), the
        one setting on GitHub the plugin changes, run by setup's Step 5 alone, after a yes whose
        question named it and that repo. Refused, exit 1 with no write, off the GitHub tracker, for a
        `repo` not shaped `owner/name` (before any call), where GitHub can't be read, where the repo
        whose settings GitHub gives here isn't `repo` (case aside, before the already-on check) or
        for an account below admin, each naming where a person turns it on. Already on, exit 0,
        `changed` false. Otherwise one write, through the tracker's `allow_auto_merge()`, to `repo`
        alone, and the setting read back: `on` is what GitHub then says, and exit 1 unless it is on.
        Writes nothing here."""
        home = main_root(root)
        cfg = load_config(home)[0]

        def said(code: int, on: bool | None, why: str | None, changed: bool = False) -> int:
            print(json.dumps({"changed": changed, "on": on, "why": why}, indent=2))
            return code

        target = cfg["archive"]["target"]
        if target != "github":
            return said(1, None, f'archive.target is {target!r}, not "github": no repo on GitHub to '
                        "change")  # fmt: skip
        if not GITHUB_REPO_RE.fullmatch(repo):
            return said(1, None, f"--repo {repo!r} isn't a repo on GitHub as owner/name: nothing was "
                        "changed")  # fmt: skip
        found = tracker(home, cfg)
        allows = {} if (away := found.unavailable()) else found.proposal(None)
        if allows.get("auto_merge") is None:
            why = away or allows.get("why") or "GitHub didn't say what the repo allows"
            return said(1, None, f"GitHub can't be read: {why}. Nothing was changed: "
                        f"{AUTO_MERGE_WHERE}")  # fmt: skip
        named = allows.get("repo")
        if not named or named.lower() != repo.lower():
            here = f"GitHub reads {named}'s settings here" if named else "GitHub named no repo here"
            return said(1, None, f"setup's yes named {repo}, but {here}. Nothing was changed: "
                        f"{AUTO_MERGE_WHERE}")  # fmt: skip
        if allows["auto_merge"]:'''
    assert old in s; s = s.replace(old, new)
    old = '''    made = found.allow_auto_merge(AUTO_MERGE_TIMEOUT)'''
    new = '''    made = found.allow_auto_merge(repo, AUTO_MERGE_TIMEOUT)'''
    assert old in s; s = s.replace(old, new)
    old = '''    "allow-auto-merge",
        "turn on GitHub's \\"Allow auto-merge\\" for this repo, after setup's yes named it: refused "
        "off the GitHub tracker or below admin; changes that one setting and nothing here",
    )
    def cli_allow_auto_merge(root: Path, home: Path, args) -> int:
        return cmd_allow_auto_merge(root)'''
    new = '''    "allow-auto-merge",
        "turn on GitHub's \\"Allow auto-merge\\" in the repo setup's yes named: refused off the "
        "GitHub tracker, below admin or where GitHub reads another repo here; changes that one "
        "setting and nothing here",
        arg("--repo", required=True, help="owner/name: the repo setup's question named, from "
            "pr-check --setup's pr_defaults.auto_merge.repo; refused where GitHub reads another"),  # fmt: skip
    )
    def cli_allow_auto_merge(root: Path, home: Path, args) -> int:
        return cmd_allow_auto_merge(root, args.repo)'''
    assert old in s, "cli"; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge or pr_check_for_setup or first_setup_is_offered or proposal_of_none or without_the_repo" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    ........................                                                 [100%]
    24 passed, 566 deselected in 2.79s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_proposal_of_none_says_what_the_repo_allows 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'rebase': Tr...e': True, ...} == {'rebase': Tr...e': True, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'repo': None} != {'repo': 'acme/reopen-drafts'}

### Call 23

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_proposal_of_none_says_what_the_repo_allows 2>&1 | grep -E "^E|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'rebase': Tr...e': True, ...} == {'rebase': Tr...e': True, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'repo': None} != {'repo': 'acme/reopen-drafts'}
    E         Use -v to get more diff

### Call 24

Command:
    uv run --group dev pytest -q tests/test_pull_request.py::test_proposal_of_none_says_what_the_repo_allows tests/test_pull_request.py::test_no_clause_is_offered_without_the_repo_s_name 2>&1 | grep -E "^E|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'allowed': False, 'role': 'admin', 'repo': None, 'offer': 'and turn on "Allow auto-merge" in None\'s settings on GitHub', ...}
    E       assert ('and turn on "Allow auto-merge" in None\'s settings on GitHub' is None)
    1 failed, 1 passed in 0.35s

### Call 25

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check_for_setup or without_the_repo" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'allowed': False, 'role': 'admin', 'repo': 'acme/reopen-drafts', 'offer': 'and turn on "Allow auto-merge" in the repo\'s settings on GitHub', ...}
    E       assert (False is False and 'and turn on ...ngs on GitHub' == 'and turn on ...ngs on GitHub'
    E
    E         - and turn on "Allow auto-merge" in acme/reopen-drafts's settings on GitHub
    E         ?                                   ^^^ ^   ----------
    E         + and turn on "Allow auto-merge" in the repo's settings on GitHub

### Call 26

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check_for_setup" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'allowed': False, 'role': 'admin', 'repo': 'acme/reopen-drafts', 'offer': 'and turn on "Allow auto-merge" in acme/reopen-drafts\'s settings on GitHub', ...}
    E           assert ('acme/reopen-drafts' in 'Turns on "Allow auto-merge" on GitHub at once, for the whole of the repo, and git can\'t undo it: it is turned off in the repo\'s settings on GitHub (Settings, General, Pull Requests).')
    1 failed, 4 passed, 585 deselected in 1.19s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check_for_setup or refuses_a_name_not" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'changed': False, 'on': None, 'why': 'setup\'s yes named a/b/c, but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, Gene
    E       assert (1 == 1 and False is False and 'owner/name' in 'setup\'s yes named a/b/c, but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, Gene
    E       AssertionError: {'changed': False, 'on': None, 'why': 'setup\'s yes named ../x, but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, Gener
    E       assert (1 == 1 and False is False and 'owner/name' in 'setup\'s yes named ../x, but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, Gener
    E       AssertionError: {'changed': False, 'on': None, 'why': 'setup\'s yes named x, but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, General,
    E       assert (1 == 1 and False is False and 'owner/name' in 'setup\'s yes named x, but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, General,
    E       AssertionError: {'changed': False, 'on': None, 'why': 'setup\'s yes named , but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, General,
    E       assert (1 == 1 and False is False and 'owner/name' in 'setup\'s yes named , but GitHub reads acme/reopen-drafts\'s settings here. Nothing was changed: turn on "Allow auto-merge" in the repo\'s settings on GitHub (Settings, General,

### Call 28

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "refuses_a_name_not or refuses_another_repo" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'changed': True, 'on': True, 'why': None}
    E       assert (0 == 1)
    E       AssertionError: {'changed': False, 'on': True, 'why': None}
    E       assert (0 == 1)
    2 failed, 6 passed, 582 deselected in 0.97s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "refuses_another_repo or turns_the_setting_on" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [['api', '-X', 'PATCH', 'repos/{owner}/{repo}', '-F', 'allow_auto_merge=true']]
    E       assert [['api', '-X'..._merge=true']] == [['api', '-X'..._merge=true']]
    E
    E         At index 0 diff: ['api', '-X', 'PATCH', 'repos/{owner}/{repo}', '-F', 'allow_auto_merge=true'] != ['api', '-X', 'PATCH', 'repos/acme/reopen-drafts', '-F', 'allow_auto_merge=true']
    E         Use -v to get more diff
    1 failed, 2 passed, 587 deselected in 0.64s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge or pr_check_for_setup or first_setup_is_offered or proposal_of_none or without_the_repo" 2>&1 | tail -2; git diff --stat
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 566 deselected in 2.69s
     scripts/land_change.py     | 35 ++++++++++++++--------
     scripts/sdlc.py            | 41 +++++++++++++++++++-------
     scripts/trackers/github.py | 31 +++++++++++---------
     tests/fake_gh.py           |  9 ++++--
     tests/test_pull_request.py | 72 ++++++++++++++++++++++++++++++++++++++++++----
     5 files changed, 144 insertions(+), 44 deletions(-)

### Call 31

Command:
    grep -n "proposal(None)\|delete_branch\|signed_in" docs/CONTRIBUTING.md docs/REFERENCE.md docs/FEATURES.md README.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:679:  auto_merge, delete_branch, signed_in, why}`, each None when it couldn't be read. `delete_branch`

### Call 32

Command:
    sed -n 672,684p docs/CONTRIBUTING.md
Exit: 0
Output:
      by name, a plain `https://` one, which a red landing attempt names in place of the pull
      request's checks page (688); without it, or for a check it leaves out, that page is named.
      `approved` and `changes_requested` are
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

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/CONTRIBUTING.md"); s = p.read_text()
    old = '''  auto_merge, delete_branch, signed_in, why}`, each None when it couldn't be read. `delete_branch`
      is whether the host deletes a merged branch itself;'''
    new = '''  auto_merge, delete_branch, repo, signed_in, why}`, each None when it couldn't be read.
      `delete_branch` is whether the host deletes a merged branch itself, and `repo` the `owner/name`
      whose settings these are, read in the same call (794);'''
    assert old in s; s = s.replace(old, new)
    old = '''- `allow_auto_merge(timeout)`: turn on the host's *Allow auto-merge*, `{why}`, None when it took,
      else the host's words (782). Optional, and the one call that changes a repo's settings: only
      `sdlc.py allow-auto-merge` makes it, behind setup's yes, whose question offers it on the GitHub
      tracker alone.'''
    new = '''- `allow_auto_merge(repo, timeout)`: turn on the host's *Allow auto-merge* in `repo`, `owner/name`,
      writing to that repo alone, `{why}`, None when it took, else the host's words (782, 794).
      Optional, and the one call that changes a repo's settings: only `sdlc.py allow-auto-merge` makes
      it, behind setup's yes, whose question names the repo and offers it on the GitHub tracker alone.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("docs/REFERENCE.md"); s = p.read_text()
    old = '''where *Allow auto-merge* is off and your account is an admin, the clause `and turn on "Allow
    auto-merge" in the repo's settings on GitHub` in setup's question. That yes runs `sdlc.py
    allow-auto-merge` after setup's commit, the one setting on GitHub the plugin changes, for the whole
    repo; git can't undo it, so it is turned off in the same settings. Below admin, setup says what to
    turn on and where instead.'''
    new = '''where *Allow auto-merge* is off and your account is an admin, the clause `and turn on "Allow
    auto-merge" in <owner/name>'s settings on GitHub` in setup's question, naming the repo whose
    settings `gh` reads from the checkout. That yes runs `sdlc.py allow-auto-merge --repo <owner/name>`
    after the yes, with or without setup's commit, the one setting on GitHub the plugin changes, for the
    whole of that repo, and refused where `gh` would read another; git can't undo it, so it is turned
    off in the same settings. Below admin, or where the repo's name can't be read, setup says what to
    turn on and where instead.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("docs/FEATURES.md"); s = p.read_text()
    old = '''`sdlc.py allow-auto-merge`, which turns on GitHub's *Allow auto-merge* for the whole repo, the one setting on GitHub the plugin changes: run by `/sdlc:setup` alone, after a yes whose question named it, where a `pr` answer or the pull request defaults drafted `[git] direct = "admin"`. Refused, with nothing changed, off the GitHub tracker or below admin, naming where a person turns it on; git can't undo it.'''
    new = '''`sdlc.py allow-auto-merge --repo <owner/name>`, which turns on GitHub's *Allow auto-merge* for the whole of that repo, the one setting on GitHub the plugin changes: run by `/sdlc:setup` alone, after a yes whose question named it and the repo, where a `pr` answer or the pull request defaults drafted `[git] direct = "admin"`, with or without setup's commit. Refused, with nothing changed, off the GitHub tracker, below admin or where GitHub reads another repo from the checkout, naming where a person turns it on; git can't undo it.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)

    p = Path("skills/setup/drafts.md"); s = p.read_text()
    old = '''also offered "yes, land it directly"` (its `direct`) and auto-merge, `turned on with your yes`
    when `auto_merge.offer` isn't null,'''
    new = '''also offered "yes, land it directly"` (its `direct`) and auto-merge, `turned on in <repo> with
    your yes`, `<repo>` its `auto_merge.repo`, when `auto_merge.offer` isn't null,'''
    assert old in s; s = s.replace(old, new)
    old = '''- **Step 4:** `offer` goes into `<commit>`, and the yes options' `preview` says it changes a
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
      or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`).'''
    new = '''- **Step 4:** `offer` goes into `<commit>`, and `auto_merge.preview`, word for word, into the yes
      options' `preview`. "Leave one out" of the `direct` line drops the clause with it.
    - **Step 5:** turn it on in `<repo>`, `pr_defaults`' `auto_merge.repo`, after `setup-commit`. The
      write runs whenever the chosen yes carried `offer`, whether or not `setup-commit` ran, so it
      still runs when Step 4's `--check` refused and the yes approved no commit. A refusal leaves the
      files, and any commit, as they are, and Step 6 says its `why`:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge --repo <repo>
      ```

    - **Step 6:** say who may land directly (`readiness`'s `direct`: the floor, or nobody; a `direct`
      line left out is offered again on the next run), and whether auto-merge will work in `<repo>`:
      on and waiting on something (`auto-merge waits on` met), on with nothing to wait on (that line's
      `do`), or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`). Where no commit was made,
      say the setting changed on GitHub in `<repo>` while the files stay uncommitted.'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    git grep -n "auto_merge(timeout)\|for the whole repo\|in the repo's settings on GitHub\`\|turned on with your yes" -- docs skills README.md scripts plugins
Exit: 0
Output:
    (Bash completed with no output)

### Call 34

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

### Call 35

Command:
    uv run --quiet --script scripts/sdlc.py accept 794 2>&1 | tail -15; git status --short
Exit: 0
Output:
      ],
      "passed": true,
      "timed_out": false,
      "base": "82fb52554867e4737b0a93d22aec9fa9e03df00a",
      "problems": [],
      "warnings": [
        "checks.md: ## The clause uses the script's words: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>",
        "checks.md: ## The docs name the repo: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: grep the file whole, its whitespace a class, grep -qzE 'a[[:space:]]+b' <file>"
      ]
    }
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/land_change.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/setup/drafts.md
     M tests/fake_gh.py
     M tests/test_pull_request.py
    ?? .sdlc/work/

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/794-setup-names-the-repo-it-changes-on-github/checks.md"); s = p.read_text()
    rep = {
    "grep -qF 'sdlc.py allow-auto-merge --repo <repo>' skills/setup/drafts.md":
    "grep -qzE 'sdlc\\.py[[:space:]]+allow-auto-merge[[:space:]]+--repo[[:space:]]+<repo>' skills/setup/drafts.md",
    "grep -cF 'for the whole repo' skills/setup/drafts.md | grep -qx 0":
    "grep -czE 'for[[:space:]]+the[[:space:]]+whole[[:space:]]+repo' skills/setup/drafts.md | grep -qx 0",
    "grep -qF 'allow_auto_merge(repo, timeout)' docs/CONTRIBUTING.md":
    "grep -qzE 'allow_auto_merge\\(repo,[[:space:]]+timeout\\)' docs/CONTRIBUTING.md",
    "grep -cF 'allow_auto_merge(timeout)' docs/CONTRIBUTING.md | grep -qx 0":
    "grep -czE 'allow_auto_merge\\(timeout\\)' docs/CONTRIBUTING.md | grep -qx 0",
    "grep -cF 'allow_auto_merge(timeout)' docs/REFERENCE.md | grep -qx 0":
    "grep -czE 'allow_auto_merge\\(timeout\\)' docs/REFERENCE.md | grep -qx 0",
    }
    for a, b in rep.items():
        assert a in s, a; s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --quiet --script scripts/sdlc.py accept 794 2>&1 | grep -A4 '"passed"\|warnings'
Exit: 0
Stages: 0 0
Output:
          "seconds": 0.0,
    --
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
    --
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
    --
      "passed": true,
      "timed_out": false,
      "base": "82fb52554867e4737b0a93d22aec9fa9e03df00a",
      "problems": [],
      "warnings": []
    }

### Call 37

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests; uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_fake_gh.py tests/test_pull_request.py tests/test_windows.py 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    E501 Line too long (107 > 100)
         --> scripts/sdlc.py:16884:101
          |
    16882 |     "setting and nothing here",
    16883 |     arg("--repo", required=True, help="owner/name: the repo setup's question named, from "
    16884 |         "pr-check --setup's pr_defaults.auto_merge.repo; refused where GitHub reads another"),  # fmt: skip
          |                                                                                                     ^^^^^^^
    16885 | )
    16886 | def cli_allow_auto_merge(root: Path, home: Path, args) -> int:
          |

    Found 1 error.
    ........................................................................ [ 93%]
    ........................................................................ [ 96%]
    ....................................................................     [100%]
    2083 passed, 1 skipped in 218.90s (0:03:38)

### Call 38

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -2 && uv run --group dev pytest -q tests/test_pull_request.py -k "allow_auto_merge" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    263 files already formatted
    16 passed, 574 deselected in 4.56s

### Call 39

Command:
    git grep -n "role, offer\|offer, do\|allow_auto_merge(timeout\|AUTO_MERGE_TIMEOUT)\|allow-auto-merge\`\|signed_in, why" -- README.md docs plugins skills scripts | head
Exit: 0
Stages: 0 0
Output:
    docs/CONTRIBUTING.md:679:  auto_merge, delete_branch, repo, signed_in, why}`, each None when it couldn't be read.
    docs/CONTRIBUTING.md:715:  Optional, and the one call that changes a repo's settings: only `sdlc.py allow-auto-merge` makes
    docs/FEATURES.md:61:- **`allow-auto-merge`**: `sdlc.py allow-auto-merge --repo <owner/name>`, which turns on GitHub's *Allow auto-merge* for the whole of that repo, the one setting on GitHub the plugin changes: run by `/sdlc:setup` alone, a
    scripts/land_change.py:1306:    """Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
    scripts/sdlc.py:16812:AUTO_MERGE_TIMEOUT = 15.0  # seconds each of `allow-auto-merge`'s calls to GitHub may take
    scripts/sdlc.py:16862:    read = found.permission(AUTO_MERGE_TIMEOUT)
    scripts/sdlc.py:16868:    made = found.allow_auto_merge(repo, AUTO_MERGE_TIMEOUT)
    scripts/trackers/github.py:457:        delete_branch, repo, signed_in, why}`, each None when it can't be read; `delete_branch` is
    scripts/trackers/github.py:567:        repo's settings, made only by `sdlc.py allow-auto-merge`."""
    skills/setup/SKILL.md:113:commit: leave `setup-commit` out), and prove it, then `allow-auto-merge` as `drafts.md` says:

### Call 40

Command:
    git grep -ln "auto-merge\|auto_merge" -- evals | head; git diff --stat
Exit: 0
Output:
     docs/CONTRIBUTING.md       | 13 +++++----
     docs/FEATURES.md           |  2 +-
     docs/REFERENCE.md          |  8 ++++--
     scripts/land_change.py     | 35 ++++++++++++++--------
     scripts/sdlc.py            | 45 ++++++++++++++++++++++-------
     scripts/trackers/github.py | 31 +++++++++++---------
     skills/setup/drafts.md     | 25 +++++++++-------
     tests/fake_gh.py           |  9 ++++--
     tests/test_pull_request.py | 72 ++++++++++++++++++++++++++++++++++++++++++----
     9 files changed, 175 insertions(+), 65 deletions(-)

### Call 41

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 794 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 20.000 tests/test_record_lifecycle.py
    remote-gate-time 0.472 tests/test_risk.py
    remote-gate-time 6.037 tests/test_setup_lifecycle.py
    remote-gate-time 0.927 tests/test_ship_ledger.py
    remote-gate-time 4.057 tests/test_ship_rounds.py
    remote-gate-time 0.469 tests/test_spawn_git.py
    remote-gate-time 6.376 tests/test_suite_shape.py
    remote-gate-time 17.972 tests/test_train_lifecycle.py
    remote-gate-time 1.619 tests/test_upstream.py
    remote-gate-time 3.291 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (1): pytest): run 52900108162
    794-setup-names-the-repo-it-changes-on-github: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 42

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: drop the argument:
    E         test_pull_request.py: test_allow_auto_merge_needs_the_repo_named: tmp_path
    E       assert ['test_pull_r...ed: tmp_path'] == []
    E
    E         Left contains one more item: 'test_pull_request.py: test_allow_auto_merge_needs_the_repo_named: tmp_path'
    E         Use -v to get more diff

### Call 43

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses "tests/test_pull_request.py::test_allow_auto_merge_needs_the_repo_named" 2>&1 | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 794 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    2 passed in 1.72s
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    794-setup-names-the-repo-it-changes-on-github: the remote gate warns: the gate mirror's Actions budget runs out in about 0.7 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 794 2>&1 | tail -3; git status --short; git log --oneline -1
Exit: 0
Output:
    794-setup-names-the-repo-it-changes-on-github: this code already passed an earlier check (2026-12-31T04:30:16Z), which the round's snapshot takes as its gate; nothing ran
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/land_change.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/setup/drafts.md
     M tests/fake_gh.py
     M tests/test_pull_request.py
    ?? .sdlc/work/
    82fb5255 Close 782-setup-applies-pull-request-defaults

