# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0bbc7a9e-3f66-4bce-a44c-eff0ec6cd59f
Task: build

### Call 1

Command:
    ls .sdlc/work/603-setup-asks-about-pr-landing/ && cat .sdlc/work/603-setup-asks-about-pr-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Writing `land = "pr"` before the register moves.** Closes would propose while `/sdlc:idea` and `/sdlc:bug` still commit to the base branch. That is the stranded commit `pr-check`'s `register` line exists to stop.
    - **Asking on the local tracker too.** `pr` needs the GitHub tracker, so it would offer something `pr-check` refuses.
    - **The subtraction: no key at all, landing chosen from branch protection.** The plugin would choose a host's way of working from a guess, and classic protection can't be read without admin rights. The question takes one answer from the per
    - **Keeping Step 6's `pr-check` offer beside the question.** That would be two ways to the same choice, one of them a bare mention nobody acts on, which is the failure the intent names.

    ## Verification

    - `./check.sh` is green: ruff, the format check, pytest (all of R1 to R7's tests, and the existing `pr-check`, readiness, setup-lifecycle and skills tests unchanged but for R7's rename) and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_pull_request.py -k "land or nudge or pr_check"` passes.
    - `checks.md`'s four sections (R8 to R12) each exit 0 when `/sdlc:ship` reruns them.
    - Run from this repo's main checkout: `uv run --quiet --script scripts/sdlc.py readiness`. This repo is on `target = "github"` with no `land` line, so a healthy result lists `{"name": "land", "status": "missing", "detail": "not chosen: …"}`
    - **The person's checks:**
      - `uv run --quiet --script scripts/sdlc.py pr-check --setup` reads GitHub with your `gh` login, and prints `facts` for this repo's base branch, a `recommend`, and `assumed: {}`.
      - After landing, run `/sdlc:setup` here and answer the question. That is this repo's own `land` choice, which nothing in this change makes for it.
      - The setup case (`sdlc.py run-cases`) is a paid run and is yours to start.

    ?? .sdlc/work/603-setup-asks-about-pr-landing/
    9ae08689 Close 613-comments-only-where-code-cant-say
    c10ba701 The builder writes a comment only where the code can't say it
    95dd2ca7 Close 612-tracker-sends-bodies-as-bytes

### Call 2

Command:
    find .sdlc/work/603-setup-asks-about-pr-landing -type f | head; git status --short -uall | head; echo $SDLC_CPUS
Exit: 0
Output:
    .sdlc/work/603-setup-asks-about-pr-landing/plan.md
    .sdlc/work/603-setup-asks-about-pr-landing/spec.md
    .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-draft.md
    .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-writer.sessions
    .sdlc/work/603-setup-asks-about-pr-landing/runs/costs.jsonl
    .sdlc/work/603-setup-asks-about-pr-landing/runs/session-start.jsonl
    .sdlc/work/603-setup-asks-about-pr-landing/runs/machine-use.jsonl
    .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-questions.md
    .sdlc/work/603-setup-asks-about-pr-landing/runs/builder.sessions
    ?? .sdlc/work/603-setup-asks-about-pr-landing/intent.md
    ?? .sdlc/work/603-setup-asks-about-pr-landing/plan.md
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/builder.sessions
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/costs.jsonl
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/held.md
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/machine-use.jsonl
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/session-start.jsonl
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-draft.md
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-questions.md
    ?? .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-writer.sessions
    1

### Call 3

Command:
    cat .sdlc/work/603-setup-asks-about-pr-landing/runs/spec-questions.md .sdlc/work/603-setup-asks-about-pr-landing/runs/held.md | head -80
Exit: 0
Stages: 0 0
Output:
    - **What counts as "pushed lately" (resolved):** distinct authors of the base branch's commits in the last 90 days, read from GitHub by login, with bots left out. It is one page of 100 commits, shown as "N or more" when full. The local `git
    - **Does a yes on an update move the register in the same run? (resolved, as the intent recommended):** no. While the register is a file, `pr-check`'s `register` line is unmet, so a `pr` answer writes nothing and names `/sdlc:setup register
    - **Does an unset `git.land` make a set-up host incomplete and nudge? (resolved, as the intent recommended):** yes. Because `setup_nudge()` doesn't read `complete`, this needs a change to the rule it shares with `complete` (R2), flagged und
    - **Recommending `local` (resolved, my reading):** the intent says to recommend `pr` only when the facts point that way, and nothing when they can't be read. I read "can't be read" as undetermined, and recommend `local` when everything is r
    - **For you: setup's rule for `pr-check` (532 R16).** This design has setup run `pr-check --setup` under its own `allowed-tools`, so the question can show the prerequisites before a yes, as the intent requires. The other way is to leave R16
    - **For you: the nudge exception in AGENTS.md.** "A release that changed nothing leaves no nudge" gains one exception (Contracts touched). It is needed for the Outcome, but it is a policy line.
    - **For you: a base branch that already refuses pushes.** On such a repo, setup's own first commit, an update's register move and the setup commit that writes `land = "pr"` all land locally, as every commit before the switch did, and need a
    - **R6 is small and not named in the intent.** `pr-check` today says "behind" for a base branch the remote doesn't have, which is the likely state on a first setup of a new repo. The new question runs `pr-check` there, so its refusal would
    - **Nits:** none were offered for these paths and the intent names none, so the Requirements section has no `Nits taken in:` line.
    - **Design notes:** none were named in the prompt, so none were read.
    HELD: 595
    SINCE: 2026-12-26T05:20:06Z
    APPROVES: spec
    RUN: 58cdb9303da8e172efd5759b66c2e90b0bb8c202281c193b2afcd9288fbcaff9
    SEEN: 581, 585, 590, 594, 600, 601
    RELEASED: 2026-12-26T22:16:14Z

### Call 4

Command:
    grep -n "def cmd_readiness\|def attribution_status\|def setup_nudge\|def drift_pending\|def cmd_pr_check\|def _base_line\|pr-check\|pr_check\|def _config_data\|def register_path\|def backend_problem\|def ids_mode\|def tracker(\|def load_config\|def _older" scripts/*.py | head -60; wc -l scripts/sdlc.py scripts/closing.py scripts/trackers/github.py
Exit: 0
Output:
    scripts/sdlc.py:143:    "resolve", "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift",
    scripts/sdlc.py:520:def backend_problem(cfg: dict) -> str | None:
    scripts/sdlc.py:688:def load_config(root: Path) -> tuple[dict, list[str], bool]:
    scripts/sdlc.py:713:def _config_data(root: Path) -> tuple[dict | None, str | None]:
    scripts/sdlc.py:875:def register_path(work: Path) -> Path:
    scripts/sdlc.py:6061:    "pr-check",
    scripts/sdlc.py:6065:def cli_pr_check(root: Path, home: Path, args) -> int:
    scripts/sdlc.py:6066:    return closing.cmd_pr_check(root)
    scripts/sdlc.py:9505:def tracker(home: Path, cfg: dict):
    scripts/sdlc.py:9540:    `pr-check` counts it among the numbers history used (595)."""
    scripts/sdlc.py:9877:def ids_mode(home: Path, cfg: dict) -> str:
    scripts/sdlc.py:15454:def attribution_status(root: Path, cfg: dict) -> tuple[str, str, str, dict | None]:
    scripts/sdlc.py:15529:def cmd_readiness(root: Path) -> int:
    scripts/sdlc.py:15793:def _older(a: str | None, b: str | None) -> bool:
    scripts/sdlc.py:16469:def drift_pending(found: dict) -> bool:
    scripts/sdlc.py:16485:def setup_nudge(root: Path) -> str | None:
       17742 scripts/sdlc.py
        5546 scripts/closing.py
        1667 scripts/trackers/github.py
       24955 total

### Call 5

Command:
    sed -n 5400,5546p scripts/closing.py
Exit: 0
Output:
            _found("deploys", not open_, "; ".join(open_)),
        ]  # fmt: skip
        settings = "in the repo's settings on GitHub"
        auto = f'turn on "Allow auto-merge" {settings}, or merge each one by hand (Rebase and merge)'
        off = f"turn it off {settings}: no release or retro counts a change merged that way"
        twice = (
            "if your CI deploys when a pull request merges, unset commands.land_deploy: close runs it"
        )
        ways = {k: None if allows.get(k) is None else not allows[k] for k in ("squash", "merge")}
        delete = f'turn on "Automatically delete head branches" {settings}: close leaves them there'
        deletes = allows.get("delete_branch")
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("merged branches deleted", deletes, unread if deletes is None else delete),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
        _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0

### Call 6

Command:
    sed -n 15440,15600p scripts/sdlc.py; echo ------; sed -n 16460,16520p scripts/sdlc.py; echo -----; sed -n 6040,6075p scripts/sdlc.py; sed -n 680,740p scripts/sdlc.py
Exit: 0
Output:
        except tomllib.TOMLDecodeError as e:
            return None, f"{HOST_DIR}/config.toml won't parse: {e}"


    def _apply_config(cfg: dict, data: dict) -> list[str]:
        """Set each of `data`'s keys in `cfg` that `CONFIG_KEYS` knows and whose value fits, and the
        warnings for the rest: `load_config()`'s reading, and `_config_at()`'s."""
        warnings = []
        for section, values in data.items():
            if section not in CONFIG_KEYS or not isinstance(values, dict):
                warnings.append(f"unknown section [{section}]")
                continue
            for key, value in values.items():
                if key not in CONFIG_KEYS[section]:
                    warnings.append(f"unknown key {section}.{key}")
                elif (section, key) == ("release", "unit"):
                    cfg[section][key], said = _unit_config(value)
                    warnings += said
                elif (section, key) == ("commands", "land_deploy_handover"):
                    # 126 and up are the shell's can't-run and signals, 1 any failure: never a

### Call 7

Command:
    sed -n 15600,15700p scripts/sdlc.py
Exit: 0
Output:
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
                rel: {"from": str(DEFAULTS_DIR / name), "present": (home / rel).is_file()}
                for rel, name in ISSUE_FORMS.items()
            }
            if cfg["archive"]["target"] == "github"
            else {},
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0

### Call 8

Command:
    grep -n "    def \|^def \|^[A-Z_]* = " scripts/trackers/github.py | head -120
Exit: 0
Stages: 0 0
Output:
    1155:    def titles(self, numbers: list[int]) -> list[dict]:
    1164:    def _parent_of(issue: dict) -> int | None:
    1168:    def _set_parent(self, ref: str, parent: int | None, have: int | None) -> str | None:
    1183:    def _comment_once(self, ref: str, seen: dict, comment: str, marker: str) -> str | None:
    1192:    def mark(
    1230:    def unmark(self, number: int, comment: str, marker: str) -> str | None:
    1245:    def needs_info(self, number: int, comment: str) -> str | None:
    1270:    def _wanted(change: dict) -> set[str]:
    1279:    def _managed(change: dict) -> set[str]:
    1284:    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
    1335:    def _sub_issues(self, change: dict, seen: dict, done: list[str], skipped: list[str]) -> None:
    1362:    def _fields(
    1396:    def _kept(issue: dict, change: dict) -> str | None:
    1406:    def _body(cls, issue: dict, change: dict) -> str:
    1412:    def sync(self, change: dict) -> dict:
    1456:    def _give_back(self, url: str, issue: dict, change: dict) -> dict:
    1474:    def _archive_seed(self, change: dict) -> tuple[str | None, str | None]:
    1491:    def _key(text: str) -> str:
    1497:    def _holds(self, issue: dict, marker: str, comments: list[str]) -> bool:
    1508:    def _fill_and_close(

### Call 9

Command:
    sed -n 1,31p scripts/trackers/github.py; sed -n 200,260p scripts/trackers/github.py; sed -n 325,402p scripts/trackers/github.py; sed -n 640,700p scripts/trackers/github.py
Exit: 0
Output:
            return str(n) if ok else None

        # ------------------------------------------------------------ numbering

        def next_guess(self) -> int | None:
            """What GitHub would most likely number the next issue: one past the newest issue or pull
            request, which share a sequence. A guess, as `next` always says; the issue decides."""
            out = self._gh(
                "api", "repos/{owner}/{repo}/issues?state=all&per_page=1", "--jq", ".[0].number // 0"
            )
            try:
                return int(out.stdout.strip() or 0) + 1 if out.returncode == 0 else None
            except ValueError:
                return None

        def lookup(self, field: str) -> tuple[list[str] | None, str | None]:
            """The values GitHub has for an issue field, or why not: the repo's open milestones, the
            people who can be assigned, or the owner's projects (which need `read:project`)."""
            if field == "milestone":
                out = self._gh(

### Call 10

Command:
    grep -n "gh" tests/conftest.py | head -60
Exit: 0
Stages: 0 0
Output:
    325:    so every step admits by its fixed weight unless a test stands a reading in; a test marked
    333:# GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
    376:    # A comment as gh gives it: who wrote it and when, the clock one tick per comment, and, on an
    407:    # The fields in gh's shapes: objects and connections, not what the state keeps.
    464:# FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    466:    print("boom: gh can't reach GitHub", file=sys.stderr)
    476:    # The workflow runs the state holds, as `gh run list --json` gives them; the tracker keeps
    495:            print("To get started with GitHub CLI, please run:  gh auth login", file=sys.stderr)
    504:            print(f"gh: {refused}", file=sys.stderr)
    509:            print("gh: Head sha didn't match expected head oid.", file=sys.stderr)
    548:    # FAKE_GH_PAGE, printed as `gh api --paginate` prints them: one array after another.
    590:              "To request it, run:  gh auth refresh -s read:project", file=sys.stderr)
    655:            # Newest first, as gh lists them, of the one base asked for.
    707:        # As gh gives it: a GraphQL connection, not a list.
    710:    # And the fields in gh's shapes: objects, not the names the state keeps.
    724:def gh(tmp_path: Path, monkeypatch):
    725:    """The fake gh on PATH; returns a reader for its state."""
    728:    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
    729:    (bin_dir / "gh").chmod(0o755)
    730:    state = tmp_path / "gh.json"

### Call 11

Command:
    sed -n 330,760p tests/conftest.py
Exit: 0
Output:
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_AFTER", raising=False)
        monkeypatch.delenv("FAKE_GH_LAG", raising=False)
        monkeypatch.delenv("FAKE_GH_ASSOC", raising=False)
        monkeypatch.delenv("FAKE_GH_PAGE", raising=False)
        return lambda: (
            json.loads(state.read_text(encoding="utf-8"))
            if state.exists()
            else {"issues": [], "calls": []}
        )


    # Claude Code, as a fake `claude` on PATH that replies as each test sets, so the factory's tests
    # (tests/test_factory_*.py) run an agent's session without a model: the `claude` fixture.
    FAKE_CLAUDE = """\
    #!/usr/bin/env python3
    import json, os, re, sys

    # As a real session streams them (244): a Bash call for each command the reply cites with an
    # `exit:` line, its result an error with `Exit code <n>` when that exit isn't 0.

### Call 12

Command:
    grep -n "pr_check\|pr-check\|^def \|^ASKED\|^@" tests/test_pull_request.py | head -120; wc -l tests/test_pull_request.py
Exit: 0
Output:
    1233:def test_an_unreadable_pull_request_stops_the_run(
    1246:def test_a_second_change_is_refreshed_after_the_first_merges(
    1274:def test_only_another_ship_measures_the_change_again(
    1301:def test_a_refresh_keeps_the_author_date(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1313:def test_a_change_shipped_again_is_measured_and_told_again(
    1337:def test_a_refresh_that_stopped_before_its_push_is_finished(
    1362:def test_a_rebase_that_conflicts_changes_nothing(
    1388:@pytest.mark.parametrize("moved", [False, True])
    1389:def test_a_merged_change_is_finished(tmp_path, fake, remote, capsys, monkeypatch, moved) -> None:
    1417:def test_a_merged_change_s_seeds_lose_their_filed_notes(
    1438:def test_two_commits_and_a_moved_base(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1452:def test_a_merge_that_isn_t_what_was_proposed_is_refused(
    1483:def test_the_deploy_and_the_cleanup_run_once_after_the_merge(
    1501:@pytest.mark.parametrize("stop", FINISHING)
    1502:@pytest.mark.parametrize("before", [True, False])
    1503:def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
    1529:def test_a_deploy_the_person_ended_is_never_opened_again(
    1551:def test_nothing_that_finishes_is_forced(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1563:def _more(tree: Path) -> str:
        3042 tests/test_pull_request.py

### Call 13

Command:
    grep -n "pr_check\|pr-check\|ASKED" tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/test_deploy_lifecycle.py:327:    """Whether a function reads a deploy's state: it calls one of the readers `ASKED` names, takes
    tests/test_deploy_lifecycle.py:331:    return bool(lifecycles.called(fn) & ASKED or keys & {"deploy", "deploys"} or named)
    tests/test_factory_loop.py:2445:REASKED = (
    tests/test_factory_loop.py:2459:    _build_report(root, 1, REASKED)
    tests/test_factory_loop.py:2467:    _build_report(root, 2, REASKED.replace("at 50?", "at 50 or 100, as before?"))
    tests/test_factory_loop.py:2473:    seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
    tests/test_factory_seed.py:2685:ASKED = "Does the drawer fit? Recommended, not decided: yes. It fits."
    tests/test_factory_seed.py:2690:    "plain": (MARK, [(ASKED, "try it on a phone", False)], []),
    tests/test_factory_seed.py:2714:        [(ASKED, "try it on a phone", True)],
    tests/test_factory_seed.py:2719:        [(ASKED, "try it on a phone", True)],
    tests/test_factory_seed.py:2724:        [(ASKED, "try it on a phone", False)],
    tests/test_factory_seed.py:2729:        [(ASKED, "try it on a phone", False)],
    tests/test_factory_seed.py:2734:        [(ASKED, "try it on a phone", False)],
    tests/test_factory_seed.py:2770:def _spike_offer(seed: str, question: str = ASKED, settles: str = "try it on a phone") -> dict:
    tests/test_factory_seed.py:2788:    want = [{"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": False}]
    tests/test_factory_seed.py:2806:        {"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": False}
    tests/test_factory_seed.py:2828:        {"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": answered}
    tests/test_factory_seed.py:2851:        f"{IDEA}'s design notes ask for a spike first ({ASKED}), but a spike can't run with the "
    tests/test_land_pr.py:39:# Landing through pull requests, its register on GitHub's issues as pr-check asks (595).
    tests/test_land_pr.py:206:# ---------------------------------------------------------------- R1, R2: pr-check before anything

### Call 14

Command:
    grep -rn "def test_pr_check\|cmd_pr_check\|test_setup_never_allows_pr_check\|test_a_release_that_changed_nothing_leaves_no_nudge\|def test_setup_s_skill_stays" tests/ | head
Exit: 0
Stages: 0 0
Output:
    tests/test_deploy_lifecycle.py:314:    "closing.cmd_pr_check": "says `deploy_line()` of each one still open",
    tests/test_setup_lifecycle.py:851:def test_a_release_that_changed_nothing_leaves_no_nudge(tmp_path, monkeypatch, capsys) -> None:
    tests/test_skills.py:1697:def test_setup_never_allows_pr_check() -> None:
    tests/test_skills.py:1704:def test_setup_s_skill_stays_under_its_budget() -> None:
    tests/test_pull_request.py:2873:    code = sdlc.closing.cmd_pr_check(root)
    tests/test_pull_request.py:2878:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    tests/test_pull_request.py:2927:def test_pr_check_names_each_prerequisite_unmet(
    tests/test_pull_request.py:2972:def test_pr_check_s_numbers_stand_above_every_one_history_used(
    tests/test_pull_request.py:2989:def test_pr_check_s_numbers_are_unknown_when_github_can_t_say(
    tests/test_pull_request.py:3005:def test_pr_check_s_register_is_met_on_issues_alone(tmp_path, fake, remote, capsys) -> None:

### Call 15

Command:
    sed -n 1,75p tests/test_pull_request.py; sed -n 190,225p tests/test_pull_request.py; sed -n 545,560p tests/test_pull_request.py; sed -n 2850,3042p tests/test_pull_request.py
Exit: 0
Output:
        root = _repo(tmp_path, READY + '[commands]\nland_deploy = "true"\n')
        fake.set(allows={"autoMergeAllowed": False, "squashMergeAllowed": True,
                         "mergeCommitAllowed": True, "deleteBranchOnMerge": False})  # fmt: skip
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0
        assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 4 + ["unknown"]
        # 532 R13: the branch it leaves behind, by the setting's own name.
        assert "Automatically delete head branches" in by_name["merged branches deleted"]["do"]
        assert "land_deploy" in by_name["land_deploy"]["do"]


    def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
        root = _repo(tmp_path, READY)
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0 and by_name["rebase merging"]["state"] == "unknown"
        assert by_name["gh signed in"]["state"] == "unknown" and "boom" in by_name["auto-merge"]["do"]
        left = by_name["merged branches deleted"]
        assert left["state"] == "unknown" and "boom" in left["do"], "532 R13"

### Call 16

Command:
    sed -n 1,80p tests/test_readiness.py; grep -n "^def \|attribution" tests/test_readiness.py | head -60
Exit: 0
Stages: 0 0
Output:
    309:def test_attribution_off_asks_for_the_object_until_the_settings_hold_it(
    314:    item, part = _attribution(root, capsys)
    316:    _settings(root, "settings.json", {"attribution": {"commit": "Ours"}})
    317:    assert _attribution(root, capsys)[1]["merge"] == sdlc.ATTRIBUTION_OFF, "another value"
    318:    _settings(root, "settings.json", {"attribution": sdlc.ATTRIBUTION_OFF})
    319:    item, part = _attribution(root, capsys)
    323:def test_attribution_off_warns_when_local_settings_override_it(tmp_path: Path, capsys) -> None:
    326:    _settings(root, "settings.json", {"attribution": sdlc.ATTRIBUTION_OFF})
    327:    _settings(root, "settings.local.json", {"attribution": {"commit": "Mine"}})
    328:    item, _ = _attribution(root, capsys)
    335:def _set_up(tmp_path: Path, capsys) -> Path:
    345:def test_a_set_up_repo_is_complete(tmp_path: Path, capsys) -> None:
    353:def test_unset_empties_once_both_commands_are_set(tmp_path: Path, capsys) -> None:
    365:def _drop_policy(root: Path) -> None:
    369:def _unfill_process(root: Path) -> None:
    375:def _unknown_key(root: Path) -> None:
    381:def _no_config(root: Path) -> None:
    394:def test_anything_left_to_draft_is_not_complete(
    405:def test_anything_drift_finds_is_not_complete(
    421:def test_readiness_lists_the_uncommitted_paths_setup_owns(tmp_path: Path, capsys) -> None:

### Call 17

Command:
    sed -n 277,420p tests/test_readiness.py
Exit: 0
Output:
        spoil(root)
        out = _readiness(root, capsys)
        assert out["complete"] is False and _items(out)[item] == status


    @pytest.mark.parametrize("found", ["breaking", "refresh", "report"])
    def test_anything_drift_finds_is_not_complete(
        found: str, tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """R1: each of drift's three lists alone keeps setup going, `report` included."""
        root = _set_up(tmp_path, capsys)
        real = sdlc.drift

        def drift(at: Path) -> dict:
            out = real(at)
            out[found] = [{"what": "x"}]
            return out

        monkeypatch.setattr(sdlc, "drift", drift)
        assert _readiness(root, capsys)["complete"] is False

### Call 18

Command:
    sed -n 618,640p scripts/trackers/github.py; grep -n "def archive_unavailable" -A15 scripts/sdlc.py; cat evals/fixtures/set-up/change/.sdlc/config.toml
Exit: 0
Output:
    9540-    `pr-check` counts it among the numbers history used (595)."""
    9541-    subjects = _git(home, "log", "--all", "--format=%s") or ""
    9542-    ids = [
    # A small repo set up for the sdlc plugin, tracked locally.

    [commands]
    # The tests are a one-liner: drafts.py imports.
    check = "python3 -c 'import drafts'"

    [docs]
    # The invariants are in AGENTS.md; there is no CLAUDE.md.
    policy = "AGENTS.md"

    [archive]
    # Tracked locally: the counter numbers changes, and nothing is mirrored.
    target = "none"

    [git]
    # Asked at setup: no agent attribution in commits.
    attribution = false

### Call 19

Command:
    sed -n 1,60p tests/test_setup_lifecycle.py | grep -v "^$"; sed -n 800,900p tests/test_setup_lifecycle.py
Exit: 0
Output:
        _default(plugin, REVIEW.replace("It asserts nothing.", "It asserts nothing real."))
        assert sdlc.setup_nudge(repo) == "set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup"
        _record(repo)
        assert sdlc.setup_nudge(repo) is None
        manifest = repo / ".sdlc" / "setup.json"
        manifest.write_text("{not json", encoding="utf-8")
        assert sdlc.setup_nudge(repo).endswith("/sdlc:setup")
        (repo / ".sdlc" / "config.toml").unlink()
        assert sdlc.setup_nudge(repo) is None, "a repo not set up gets no nudge"


    def test_a_report_only_drift_keeps_the_nudge(repo, plugin, monkeypatch, capsys) -> None:
        """R3: a new config key alone is drift setup would draft from, so the nudge and `complete`
        agree that setup has something to do."""
        manifest = _record(repo)
        manifest["config_keys"].remove("metrics.stop_allowance")
        (repo / ".sdlc" / "setup.json").write_text(json.dumps(manifest), encoding="utf-8")
        monkeypatch.setattr(sdlc, "plugin_version", lambda: "1.2.0")
        found = sdlc.drift(repo)
        assert found["report"] and not found["breaking"] and not found["refresh"]

### Call 20

Command:
    grep -n "^def _record\|^def repo\|^def plugin\|^def _setup\b\|^def _setup(" -A14 tests/test_setup_lifecycle.py | head -80; sed -n 1680,1720p tests/test_skills.py
Exit: 0
Output:
        assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]


    def test_setup_s_skill_stays_under_its_budget() -> None:
        """A rerun on a set-up repo reads `SKILL.md` alone: what only drafting needs is in drafts.md."""
        lines = len(BY_ID["sdlc:setup"].read_text(encoding="utf-8").splitlines())
        assert lines <= 150, f"setup's SKILL.md is {lines} lines"


    def test_tune_s_side_file_stays_short() -> None:
        """561 R12: `tune.md` holds the goal, the outlets and the order of the writes: the figures are
        the script's, so prose saying what to read has nothing to add."""
        lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()
        assert len(lines) <= 70, f"setup's tune.md is {len(lines)} lines"


    def test_setup_learns_where_its_risky_path_candidates_live() -> None:
        """R8 (nit 2026-11-03-16): Step 2 offers CI workflows and release scripts as risky paths, so
        Step 1 reads them."""
        step1 = _steps("setup", "drafts.md")["1"]

### Call 21

Command:
    cat -n skills/setup/SKILL.md
Exit: 0
Output:
     131 reset, what was taken and what was left in `report` and why. With `archive.target` `github`, offer
     132 `sdlc.py pr-check` (what `[git] land = "pr"` needs), run only if the human asks. End with each
     133 commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for the
     134 human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
     135 below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:
     136
     137 ```
     138 git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
     139 git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
     140 ```
     141
     142 Then the next step: `/sdlc:intent` for the first change.
     143
     144 ## Out of scope
     145
     146 - Pushing the base branch, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
     147 - Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
     148 - Writing templates in `.sdlc/templates/`. The plugin's are generic; a repo adds its own later.
     149 - Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
     150 - Recording the profile. The answers steer the drafts; no config key keeps them.

### Call 22

Command:
    cat -n skills/setup/drafts.md
Exit: 0
Output:
     219   doc's severities, most severe first. They give a person filing an issue the fields
     220   `/sdlc:triage` reads into an entry. One already `present` is the repo's: never redraft it. Once
     221   written, both are the repo's too: no later setup proposes changes to them, and
     222   `/sdlc:uninstall` leaves them.
     223 - **What the plugin update changed** (`drift`), on a repo already set up. Show `breaking` first,
     224   each with what it breaks and its `fix`: a retired key is edited to the key that replaced it, an
     225   override lacking a heading or key gets it back (or a `reset`). A `factory` entry, in `breaking`
     226   or `report` (`deprecated`, the one `report` class drafted without being asked), is drafted as
     227   its `proposed` edit to `.sdlc/factory.toml`, shown as a diff from the file to it: its key's one
     228   line (`line`, `text`) taken out, every other line as written, and its `fix` saying what that
     229   changes. One with no `proposed` (`drift` ran in a change's worktree, or the key isn't a plain
     230   top-level line) is shown with its `fix` and no edit. Then each `refresh` doc as one
     231   diff from the host's text to its `proposed`, naming each block taken and whether the plugin
     232   `added`, `refreshed` or `removed` it. Then `report`, with no edit drafted: for a `conflict`,
     233   both texts side by side, for the human to merge by hand or leave; for `differs`, that there is
     234   no record of who changed the block, so it's theirs to judge; for `new` keys, the default and
     235   where `docs/REFERENCE.md` says what it does. A `report` item the human asks to take becomes a
     236   draft like any other, and goes back through Step 4.
     237
     238 Then Step 4 in `SKILL.md`: the WAIT that approves every draft above.

### Call 23

Command:
    git grep -n "pr-check" -- ':!scripts/closing.py' ':!.sdlc/work' | grep -v "^tests/test_pull_request.py" | head -40
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/skills/land/pr.md:28:  rebased past the ones before it and its records amended in. Then it runs `sdlc.py pr-check`
    scripts/sdlc.py:143:    "resolve", "close", "deployed", "pr-check", "sync", "lookup", "config", "readiness", "drift",
    scripts/sdlc.py:6061:    "pr-check",
    scripts/sdlc.py:9540:    `pr-check` counts it among the numbers history used (595)."""
    skills/setup/SKILL.md:61:`pr-check` offer; with `uncommitted` not empty, its refresh commit for those paths.
    skills/setup/SKILL.md:132:`sdlc.py pr-check` (what `[git] land = "pr"` needs), run only if the human asks. End with each
    tests/test_autopilot.py:4378:    prerequisite `sdlc.py pr-check` finds unmet refuses before anything is asked or written,
    tests/test_autopilot.py:4384:    assert code == 1 and "pr-check couldn't be read" in " ".join(out["refusals"]), out
    tests/test_autopilot.py:4385:    assert ["pr-check"] in fake_sdlc and out.get("question") is None
    tests/test_land_pr.py:39:# Landing through pull requests, its register on GitHub's issues as pr-check asks (595).
    tests/test_land_pr.py:206:# ---------------------------------------------------------------- R1, R2: pr-check before anything
    tests/test_land_pr.py:239:    `sdlc.py pr-check` first and refuse while a prerequisite is unmet, naming it and pr-check's way
    tests/test_land_pr.py:420:    and no `pr-check`, and the train lands as it always has."""
    tests/test_land_pr.py:427:    asked = [c for c in calls if c[0] in ("close", "pr-check")]
    tests/test_land_pr.py:455:    """R8: a teammate's commit on the remote's base after the gate: `land --close` runs pr-check
    tests/test_skills.py:1698:    """532 R16: setup only names `pr-check`, which reads the network: no rule of its own, or of the
    tests/test_skills.py:1700:    assert not [r for r in _bash_rules(BY_ID["sdlc:setup"]) if "pr-check" in r]
    tests/test_skills.py:1701:    assert not [r for r in sdlc.ALLOW_RULES if "pr-check" in r]
    tests/test_train.py:6898:    --begin` refuses before it writes its state while `sdlc.py pr-check` finds a prerequisite
    tests/test_train.py:6906:    assert code == 1 and out["refusals"][0].startswith("pr-check: tracker is unmet"), out

### Call 24

Command:
    sed -n 520,560p docs/REFERENCE.md; grep -n "After an update" docs/REFERENCE.md; grep -n "attribution" README.md | head; grep -n "Writing a tracker" -A60 docs/CONTRIBUTING.md | grep -n "optional\|next_guess\|open_proposals\|proposal" | head
Exit: 0
Stages: 0 0 0
Output:
      `/sdlc:setup register` moves it;
    - *Allow rebase merging* on in the repo's settings;
    - git 2.40 or later;
    - the local base branch where the remote's is, no change part way through a close, and no open
      deploy.

    It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off,
    merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.
    Then land an ordinary change that sets `land = "pr"`.

    **Its limits:**

    12:- [After an update: refresh, reset, uninstall](#after-an-update-refresh-reset-uninstall)
    948:## After an update: refresh, reset, uninstall
    68:changes tracked on GitHub or locally. It asks whether Claude's attribution should appear in your
    7:533-  `claim(slug, title, tier, used)`, `drop(url, why)`, `next_guess()`: only when it can;
    15:541-- `ci(branch, sha, timeout)`, optional: CI on commit `sha` of `branch`, reading the network within
    23:549-- `issues_url(url)`, optional: what an issue's number goes after to link it, for the repo a git
    46:572-A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
    56:582-- `proposal(ref, timeout=None)`: one pull request read by number or branch: `{number, url, state,

### Call 25

Command:
    sed -n 570,600p docs/CONTRIBUTING.md; sed -n 948,990p docs/REFERENCE.md; sed -n 62,75p README.md; grep -n "Setup: \`drift()\`" -A3 AGENTS.md
Exit: 0
Output:
    cache and reaches the network.

    ```
    /sdlc:setup
    ```

    It reads the repo the way `/init` does and first asks what kind of repo it is, proposing each
    answer: lightweight (a throwaway, a spike) or a product with users, one person or a team, and
    changes tracked on GitHub or locally. It asks whether Claude's attribution should appear in your
    commits and pull requests, and with it off, hides those lines through `.claude/settings.json`.
    Then it asks only what it can't work out (your gate command,
    anything slow worth checking separately, what a design here must never break), and drafts:

    - `.sdlc/config.toml`: the commands the skills run, such as your test-and-lint gate;
    - `.sdlc/SDLC.md`, your answers to the plugin's process guide: the failure your process stops,
      what is always Tier 2 here, your gate, how a commit reaches your users. The guide itself (tiers,
    254:**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    255-writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so a
    256-block the host changed is never proposed. `status`'s nudge (`setup_nudge()`) and `complete` share
    257-one rule (`drift_pending()`), so a release that changed nothing leaves no nudge. `breaking` is only

### Call 26

Command:
    grep -n "flag\|option" tests/test_feature_map.py | head -20; grep -n "def arg\b\|^def arg(" -A5 scripts/sdlc.py | head; grep -n "\"\-\-installed\"" scripts/sdlc.py | head -3
Exit: 0
Stages: 0 0
Output:
    128:    good = line.format("`flag:--worktree` (wrap), `agent:Explore` (keep)")
    130:        [("x", "flag", "--worktree", "wrap"), ("x", "agent", "Explore", "keep")],
    397:# optional `module.` prefix.
    98:def arg(*names: str, **kwargs) -> tuple:
    99-    """One `add_argument` call, recorded for `_parser()` to make."""
    100-    return ("arg", names, kwargs)
    101-
    102-
    103-def exclusive(*args: tuple, required: bool = False) -> tuple:
    16648:        arg("--installed", action="store_true", help="whether to restart before setup; no network"),

### Call 27

Command:
    sed -n 9505,9526p scripts/sdlc.py; sed -n 9877,9895p scripts/sdlc.py; sed -n 520,540p scripts/sdlc.py; sed -n 870,880p scripts/sdlc.py; grep -n "^def work_dir" -A8 scripts/sdlc.py; grep -n "^from\|^import" scripts/closing.py
Exit: 0
Output:
    65:from __future__ import annotations
    67:import difflib
    68:import hashlib
    69:import json
    70:import os
    71:import platform
    72:import re
    73:import secrets
    74:import shlex
    75:import subprocess
    76:import sys
    77:import tempfile
    78:import threading
    79:from collections.abc import Callable, Iterator
    80:from contextlib import ExitStack, contextmanager, suppress
    81:from datetime import UTC, date, datetime, timedelta
    82:from datetime import time as dtime
    83:from functools import partial
    84:from pathlib import Path
    86:import frontmatter

### Call 28

Command:
    sed -n 420,460p tests/test_readiness.py; grep -n "def gh\b\|def gh(" tests/conftest.py
Exit: 0
Output:
        (root / ".claude").mkdir()
        (root / ".sdlc" / "config.toml").write_text("[commands]\n", encoding="utf-8")
        (root / ".sdlc" / "REVIEW.md").write_text("# Review\n", encoding="utf-8")
        manifest = {"version": "1.5.0", "docs": {"review": {"path": ".sdlc/REVIEW.md"}},
                    "created": [".sdlc/config.toml"]}  # fmt: skip
        (root / ".sdlc" / "setup.json").write_text(json.dumps(manifest), encoding="utf-8")
        (root / ".claude" / "settings.json").write_text("{}\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "set up")
        clean = _readiness(root, capsys)
        assert clean["uncommitted"] == []
        (root / ".sdlc" / "setup.json").write_text(json.dumps(manifest | {"version": "1.11.0"}))
        (root / ".claude" / "settings.json").write_text('{"permissions": {}}\n', encoding="utf-8")
        (root / "README.md").write_text("edited\n", encoding="utf-8")
        out = _readiness(root, capsys)
        assert out["uncommitted"] == [".claude/settings.json", ".sdlc/setup.json"]
        assert out["complete"] == clean["complete"]
        (root / ".sdlc" / "REVIEW.md").write_text("# Review\n\nmore\n", encoding="utf-8")
        assert ".sdlc/REVIEW.md" in _readiness(root, capsys)["uncommitted"]
    724:def gh(tmp_path: Path, monkeypatch):

### Call 29

Command:
    cat >> tests/test_readiness.py <<'EOF'


    # ---------------------------------------------------------------- 603: the landing question


    def _on_github(root: Path, land: str | None = None) -> None:
        """The set-up repo tracked on GitHub, with `land` written under `[git]` when given."""
        config = root / ".sdlc" / "config.toml"
        text = config.read_text(encoding="utf-8").replace('target = "none"', 'target = "github"')
        if land is not None:
            text = text.replace("[git]\n", f'[git]\nland = "{land}"\n')
        config.write_text(text, encoding="utf-8", newline="\n")
        if not _git(root, "remote"):
            _git(root, "remote", "add", "origin", "https://github.com/o/r.git")


    def test_an_unset_land_on_github_is_a_question_for_setup(tmp_path: Path, capsys, gh) -> None:
        """603 R1: no `land` under `[git]` on the GitHub tracker is a question setup still asks, so
        setup isn't complete until it is answered."""
        root = _set_up(tmp_path, capsys)
        _on_github(root)
        out = _readiness(root, capsys)
        item = _by_name(root, capsys)["land"]
        assert item["status"] == "missing" and item["detail"].startswith("not chosen"), item
        assert not item["required"] and out["complete"] is False
        _on_github(root, "local")
        assert _readiness(root, capsys)["complete"] is True, "the answer alone was missing"


    @pytest.mark.parametrize("value", ["local", "pr"])
    def test_a_written_land_is_answered_either_way(tmp_path: Path, capsys, gh, value) -> None:
        """603 R1: either value written is an answer, named in the item."""
        root = _set_up(tmp_path, capsys)
        _on_github(root, value)
        item = _by_name(root, capsys)["land"]
        assert item["status"] == "ok" and item["detail"].startswith(f"{value}:"), item


    def test_a_local_tracker_gets_no_land_item(tmp_path: Path, capsys) -> None:
        """603 R1: off GitHub nothing is asked, and `complete` is what it was."""
        root = _set_up(tmp_path, capsys)
        out = _readiness(root, capsys)
        assert "land" not in _items(out) and out["complete"] is True
        assert "land" not in _items(_readiness(_repo(tmp_path / "bare"), capsys))
    EOF
    sed -n 205,215p tests/test_readiness.py
Exit: 0
Output:
        (root / ".sdlc" / "PROJECT.md").write_text("no frontmatter\n", encoding="utf-8")
        item = next(i for i in _readiness(root, capsys)["items"] if i["name"] == "docs.project")
        assert item["status"] == "warn" and "no frontmatter" in item["detail"]


    def _by_name(root: Path, capsys) -> dict[str, dict]:
        return {i["name"]: i for i in _readiness(root, capsys)["items"]}


    def test_the_product_doc_is_off_until_it_exists_and_evidence_waits_for_it(
        tmp_path: Path, capsys

### Call 30

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_readiness.py -k "land" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
        @pytest.mark.parametrize("value", ["local", "pr"])
        def test_a_written_land_is_answered_either_way(tmp_path: Path, capsys, gh, value) -> None:
            """603 R1: either value written is an answer, named in the item."""
            root = _set_up(tmp_path, capsys)
            _on_github(root, value)
    >       item = _by_name(root, capsys)["land"]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'land'

    tests/test_readiness.py:479: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_readiness.py::test_an_unset_land_on_github_is_a_question_for_setup
    FAILED tests/test_readiness.py::test_a_written_land_is_answered_either_way[local]
    FAILED tests/test_readiness.py::test_a_written_land_is_answered_either_way[pr]
    3 failed, 1 passed, 32 deselected in 1.26s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py -k "unchosen_land" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E        +    where <function setup_nudge at 0x107bc3380> = sdlc.setup_nudge

    tests/test_setup_lifecycle.py:889: AssertionError
    ----------------------------- Captured stdout call -----------------------------
      wrote  .sdlc/setup.json  (plugin 1.1.0, 1 doc(s))
    =========================== short test summary info ============================
    FAILED tests/test_setup_lifecycle.py::test_an_unchosen_land_keeps_the_nudge_until_setup_records
    1 failed, 84 deselected in 0.15s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py -k "land or nudge" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    .........                                                                [100%]
    9 passed, 112 deselected in 2.03s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_an_unset_land_on_github_is_a_question_for_setup 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'land', 'status': 'ok', 'detail': 'local: changes land on the base branch here', 'required': False}
    E       assert ('ok' == 'missing'
    E
    E         - missing
    E         + ok)

### Call 34

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_a_local_tracker_gets_no_land_item 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('land' not in {'work': 'ok', 'config': 'ok', 'docs.process': 'ok', 'docs.review': 'ok', ...})
    E        +  where {'work': 'ok', 'config': 'ok', 'docs.process': 'ok', 'docs.review': 'ok', ...} = _items({'ready': True, 'complete': True, 'unset': ['commands.build', 'commands.scan'], 'proposal': None, ...})
    1 failed in 0.25s

### Call 35

Command:
    uv run --group dev pytest -q tests/test_setup_lifecycle.py::test_an_unchosen_land_keeps_the_nudge_until_setup_records 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert None == 'set up with 1.1.0, the plugin is 1.2.0  /sdlc:setup'
    E        +  where None = <function setup_nudge at 0x109704fe0>(PosixPath('<tmp>/pytest-of-<user>/pytest-1494/test_an_unchosen_land_keeps_th0/repo'))
    E        +    where <function setup_nudge at 0x109704fe0> = sdlc.setup_nudge

### Call 36

Command:
    uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 59%]
    .................................................                        [100%]
    121 passed in 8.62s

### Call 37

Command:
    cat >> tests/test_pull_request.py <<'EOF'


    # ---------------------------------------------------------------- 603: the landing question's facts

    SINCE = "2026-09-28T00:00:00Z"
    TEAM = [{"login": "ana"}, {"login": "bo"}, {"login": "ana"}, {"login": "dependabot[bot]"},
            {"email": "cy@example.com"}]  # fmt: skip


    def _facts(home: Path, base: str = "main") -> dict:
        return _tracker(home).land_facts(base, SINCE, 15.0)


    @pytest.mark.parametrize(
        "land, requires_pr, protected",
        [
            ({"branch": "protected", "rules": [{"type": "pull_request"}]}, True, True),
            ({"rules": [{"type": "deletion"}, {"type": "pull_request"}]}, True, False),
            ({"branch": "protected", "reviews": "on"}, True, True),
            ({"branch": "protected", "reviews": "off"}, False, True),
            ({"rules": [{"type": "deletion"}]}, False, False),
        ],
    )
    def test_land_facts_reads_each_fact(tmp_path, fake, land, requires_pr, protected) -> None:
        """603 R3: a ruleset's pull request rule, or classic protection's reviews, requires pull
        requests; distinct authors by login, else email, bots left out, from one page since `since`."""
        fake.set(land={**land, "org": True, "commits": TEAM})
        facts = _facts(tmp_path)
        assert facts == {"requires_pr": requires_pr, "protected": protected, "organisation": True,
                         "authors": 3, "capped": False, "why": {}}  # fmt: skip
        (commits,) = [c for c in fake.ran("api") if "/commits?" in c[1]]
        assert "sha=main" in commits[1] and "per_page=100" in commits[1], commits
        assert "since=2026-09-28" in commits[1].replace("%3A", ":"), commits


    def test_land_facts_says_a_full_page_is_capped(tmp_path, fake) -> None:
        """603 R3: one page of 100 is read, and a full one says so."""
        fake.set(land={"commits": [{"login": f"p{k}"} for k in range(120)]})
        facts = _facts(tmp_path)
        assert facts["authors"] == 100 and facts["capped"] is True, facts


    @pytest.mark.parametrize("land", [{"branch": "missing"}, {"commits": "empty"}])
    def test_land_facts_on_a_new_repo_is_none_and_unprotected(tmp_path, fake, land) -> None:
        """603 R3: a base GitHub doesn't have yet, or an empty repo, is 0 authors, unprotected and
        needing no pull request; a missing branch's commits aren't read at all."""
        fake.set(land=land)
        facts = _facts(tmp_path)
        assert (facts["authors"], facts["requires_pr"], facts["protected"]) == (0, False, False), facts
        assert facts["why"] == {} and facts["organisation"] is False
        if land.get("branch") == "missing":
            assert not [c for c in fake.ran("api") if "/commits?" in c[1]]


    def test_land_facts_is_unknown_where_github_can_t_say(tmp_path, fake, monkeypatch) -> None:
        """603 R3: what can't be read is null with why, never guessed: a protected branch whose
        reviews only an admin may see, with no ruleset rule; or GitHub not answering at all."""
        fake.set(land={"branch": "protected", "reviews": "denied", "org": True, "commits": TEAM})
        facts = _facts(tmp_path)
        assert facts["requires_pr"] is None and "Not Found" in facts["why"]["requires_pr"], facts
        assert facts["protected"] is True and facts["authors"] == 3 and set(facts["why"]) == {
            "requires_pr"}  # fmt: skip
        fake.set(land={"branch": "protected", "reviews": "off", "rules": "fail"})
        facts = _facts(tmp_path)
        assert facts["requires_pr"] is None and "boom" in facts["why"]["requires_pr"], facts
        monkeypatch.setenv("FAKE_GH_FAIL", "all")
        facts = _facts(tmp_path)
        fields = ("requires_pr", "protected", "organisation", "authors")
        assert [facts[f] for f in fields] == [None] * 4, facts
        assert set(facts["why"]) == set(fields) and all(facts["why"].values()), facts


    WRITES = {"--method", "-X", "-f", "-F", "--field", "--raw-field", "--input"}


    @pytest.mark.parametrize(
        "land",
        [{"branch": "protected", "reviews": "denied", "commits": TEAM}, {"branch": "missing"},
         {"branch": "protected", "reviews": "on"}, {"commits": "empty", "org": "fail"}],
    )  # fmt: skip
    def test_land_facts_only_reads(tmp_path, fake, land) -> None:
        """603 R3: every call is `gh repo view` or a `gh api` GET: no method, no field, no input."""
        fake.set(land=land)
        _facts(tmp_path)
        calls = fake()["calls"]
        assert calls and all(c[:2] == ["repo", "view"] or c[0] == "api" for c in calls), calls
        assert not [c for c in calls if WRITES & set(c)], calls
        assert not fake()["issues"] and not fake()["prs"]


    U = None
    # requires_pr, organisation, authors (2 a team, 1 not, None unread), and what it recommends: the
    # rule `requires_pr or (organisation and a team)` in three-valued logic, row by row.
    ADVICE_TABLE = [
        (True, True, 2, "pr"), (True, True, 1, "pr"), (True, True, U, "pr"),
        (True, False, 2, "pr"), (True, False, 1, "pr"), (True, False, U, "pr"),
        (True, U, 2, "pr"), (True, U, 1, "pr"), (True, U, U, "pr"),
        (False, True, 2, "pr"), (False, True, 1, "local"), (False, True, U, U),
        (False, False, 2, "local"), (False, False, 1, "local"), (False, False, U, "local"),
        (False, U, 2, U), (False, U, 1, "local"), (False, U, U, U),
        (U, True, 2, "pr"), (U, True, 1, U), (U, True, U, U),
        (U, False, 2, U), (U, False, 1, U), (U, False, U, U),
        (U, U, 2, U), (U, U, 1, U), (U, U, U, U),
    ]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("requires_pr, organisation, authors, said", ADVICE_TABLE)
    def test_land_advice_truth_table(requires_pr, organisation, authors, said) -> None:
        """603 R4: a definite true is `pr`, a definite false `local`, anything undetermined None, with
        why either way; a capped count is a lower bound, so it can only make the result true."""
        facts = {"requires_pr": requires_pr, "organisation": organisation, "authors": authors,
                 "capped": False, "protected": None, "why": {}}  # fmt: skip
        recommend, why = sdlc.closing.land_advice(facts)
        assert recommend == said and why, (recommend, why)
        if authors == 1:
            capped = sdlc.closing.land_advice({**facts, "capped": True})[0]
            assert capped == ("pr" if said == "pr" else U if said == "local" and organisation is not
                              False and requires_pr is not True else said)  # fmt: skip
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts or land_advice" 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_pull_request.py::test_land_advice_truth_table[None-False-None-None]
    FAILED tests/test_pull_request.py::test_land_advice_truth_table[None-None-2-None]
    FAILED tests/test_pull_request.py::test_land_advice_truth_table[None-None-1-None]
    FAILED tests/test_pull_request.py::test_land_advice_truth_table[None-None-None-None]
    40 failed, 485 deselected in 1.57s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts or land_advice or capped_count" 2>&1 | grep "^E " | sort | uniq -c | head
Exit: 0
Stages: 1 0 0 0 0
Output:
      13 E       AttributeError: 'Tracker' object has no attribute 'land_facts'
      32 E       AttributeError: module 'sdlc_closing' has no attribute 'land_advice'

### Call 39

Command:
    sed -n 120,132p scripts/trackers/github.py
Exit: 0
Output:
    # merges at once a pull request nothing blocks. The mutation refuses such a one instead, and one
    # whose head isn't the commit named, which somebody pushed since.
    AUTO_MERGE = (
        "mutation($id: ID!, $head: GitObjectID) { enablePullRequestAutoMerge(input: "
        "{pullRequestId: $id, expectedHeadOid: $head, mergeMethod: REBASE}) { clientMutationId } }"
    )
    # A check's or a commit status's words that are not a pass: still going, and failed.
    # How many of the base branch's commits `land_facts()` reads: one page, GitHub's largest.
    LAND_PAGE = 100
    PR_PENDING = ("PENDING", "EXPECTED")
    PR_PASSED = ("SUCCESS", "NEUTRAL", "SKIPPED")

### Call 40

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts" 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    13 passed, 517 deselected in 2.53s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts_reads_each_fact" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'requires_pr...hors': 3, ...} == {'requires_pr...hors': 3, ...}
    E
    E         Omitting 5 identical items, use -vv to show
    E         Differing items:

### Call 42

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts_reads_each_fact" 2>&1 | grep -E "^E  |passed|failed" | tail -4
Exit: 0
Stages: 1 0 0
Output:
    E         Differing items:
    E         {'authors': 4} != {'authors': 3}
    E         Use -v to get more diff
    5 failed, 525 deselected in 0.90s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts_reads_each_fact" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E         {'requires_pr': None} != {'requires_pr': False}
    E         Use -v to get more diff
    1 failed, 4 passed, 525 deselected in 0.78s

### Call 44

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts_on_a_new_repo" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E         At index 1 diff: None != False
    E         Use -v to get more diff
    1 failed, 1 passed, 528 deselected in 0.38s

### Call 45

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .............                                                            [100%]
    13 passed, 517 deselected in 1.94s

### Call 46

Command:
    cat >> tests/test_pull_request.py <<'EOF'


    # ---------------------------------------------------------------- 603: pr-check for setup


    def _for_setup(root: Path, capsys) -> tuple[int, dict, dict]:
        capsys.readouterr()
        code = sdlc.closing.cmd_pr_check(root, setup=True)
        out = json.loads(capsys.readouterr().out)
        return code, out, {p["name"]: p for p in out["prerequisites"]}


    def _untouched(root: Path, remote: Path, fake) -> tuple:
        return _refs(root), _refs(remote), _git(root, "status", "--porcelain", "--ignored"), fake()[
            "prs"], fake()["issues"]  # fmt: skip


    def test_pr_check_for_setup_reads_the_facts_and_recommends(tmp_path, fake, remote, capsys) -> None:
        """603 R5: `--setup` adds the facts, with the base and the window, the recommendation and
        nothing assumed on a repo with its config; it changes nothing here or on the remote."""
        root = _repo(tmp_path, READY)
        fake.set(land={"branch": "protected", "rules": [{"type": "pull_request"}], "org": True,
                       "commits": TEAM})  # fmt: skip
        before = _untouched(root, remote, fake)
        code, out, _ = _for_setup(root, capsys)
        assert code == 0 and out["recommend"] == "pr" and out["assumed"] == {}, out
        facts = out["facts"]
        assert facts["base"] == "main" and facts["days"] == 90 and facts["requires_pr"] is True, facts
        assert facts["authors"] == 3 and facts["organisation"] is True and facts["why"] == {}, facts
        since = next(c[1] for c in fake.ran("api") if "/commits?" in c[1]).replace("%3A", ":")
        assert f"since={(date.today() - sdlc.closing.timedelta(days=90)).isoformat()}" in since
        assert _untouched(root, remote, fake) == before
        fake.set(land={"rules": "fail", "branch": "fail"})
        _, out, _ = _for_setup(root, capsys)
        assert out["recommend"] is None and out["recommend_why"], out
        capsys.readouterr()
        sdlc.closing.cmd_pr_check(root)
        assert not {"facts", "recommend", "assumed"} & set(json.loads(capsys.readouterr().out))


    @pytest.mark.parametrize("register", [False, True])
    def test_pr_check_for_a_first_setup_judges_the_config_it_would_write(
        tmp_path, fake, remote, capsys, register
    ) -> None:
        """603 R5: with no config, the prerequisites are judged as on the GitHub tracker, and with no
        register file, on issues too, each named in `assumed`; nothing is written for either."""
        root = _repo(tmp_path, READY)
        gone = [".sdlc/config.toml"] + ([] if register else [".sdlc/work/inbox.md"])
        _git(root, "rm", "-q", *gone)
        _git(root, "commit", "-q", "-m", "Not set up")
        _git(root, "push", "-q", "origin", "main")
        before = _untouched(root, remote, fake)
        code, out, by_name = _for_setup(root, capsys)
        issues = {} if register else {"register.backend": "issues"}
        assert out["assumed"] == {"archive.target": "github", **issues}, out
        assert by_name["tracker"]["state"] == by_name["numbers"]["state"] == "met", out
        assert by_name["register"]["state"] == ("unmet" if register else "met"), out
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
        assert "behind" not in line["do"] and "pull" not in line["do"], line
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "for_setup or for_a_first_setup or remote_lacks" 2>&1 | grep -E "^E  |passed|failed" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    E       TypeError: cmd_pr_check() got an unexpected keyword argument 'setup'
    E       TypeError: cmd_pr_check() got an unexpected keyword argument 'setup'
    E       TypeError: cmd_pr_check() got an unexpected keyword argument 'setup'
    E       AssertionError: {'name': 'base branch', 'state': 'unmet', 'do': "main is behind origin's: run `git pull --ff-only` on it"}
    E       assert ('origin has no main yet' in "main is behind origin's: run `git pull --ff-only` on it")
    4 failed, 530 deselected in 0.95s

### Call 47

Command:
    grep -n "def _emit" -A6 scripts/closing.py | head; grep -n "trunk_refusal\b" scripts/sdlc.py | head -2
Exit: 0
Stages: 0 0
Output:
    1409:def _emit(report: dict, code: int) -> int:
    1410-    """Print close's report, its keys in the order the steps wrote them, and return `code`. A name
    1411-    that isn't UTF-8, which a release reads (593), prints as JSON's escape."""
    1412-    print(sdlc._json_text(report))
    1413-    return code
    1414-
    1415-
    858:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    1030:        warnings.append(f"git.base: {trunk_refusal(home, None)}")

### Call 48

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_ or for_setup or for_a_first_setup or remote_lacks or capped_count or pr_check" 2>&1 | grep -E "^E  |passed|failed" | tail -8
Exit: 0
Stages: 1 0 0
Output:
    E
    E         'behind' is contained here:
    E            to go into and 'pull' not in 'origin has ...e to go into'
    E
    E         'pull' is contained here:
    E           in`, so a pull request has a base to go into
    E         ?           ++++)
    1 failed, 73 passed, 460 deselected in 9.67s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_ or for_setup or for_a_first_setup or remote_lacks or capped_count or pr_check" 2>&1 | grep -E "^E  |passed|failed" | tail -8
Exit: 0
Stages: 0 0 0
Output:
    74 passed, 460 deselected in 9.46s

### Call 50

Command:
    uv run --quiet --script scripts/sdlc.py pr-check --help | tail -5
Exit: 0
Stages: 0 0
Output:
    options:
      -h, --help  show this help message and exit
      --setup     also the facts setup's landing question shows, and its
                  recommendation; with no config, judged against what a first
                  setup would write

### Call 51

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "land_advice_truth_table" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ('local', 'nothing read points to pull requests: changes land here, as today')
    E       assert ('local' == None)
    11 failed, 16 passed, 507 deselected in 0.58s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "capped_count" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'local' == None
    E       AssertionError: assert 'local' == None
    2 failed, 3 passed, 529 deselected in 0.30s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "for_a_first_setup" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E         {'register.backend': 'issues'}
    E         Use -v to get more diff
    1 failed, 1 passed, 532 deselected in 1.04s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "for_setup_reads" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'recommend'
    1 failed, 533 deselected in 0.37s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_pull_request.py -k "for_setup_reads" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: repos/{owner}/{repo}/commits?sha=main&since=2026-11-26T00:00:00Z&per_page=100
    E       assert 'since=2026-09-27T00:00:00Z' in 'repos/{owner}/{repo}/commits?sha=main&since=2026-11-26T00:00:00Z&per_page=100'
    1 failed, 533 deselected in 0.43s

### Call 56

Command:
    uv run --group dev pytest -q -n 1 tests/test_pull_request.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ..............................                                           [100%]
    533 passed, 1 skipped in 352.60s (0:05:52)

### Call 57

Command:
    grep -n "^SDLC\b\|^SDLC =\|^SETUP_COMMIT" tests/test_skills.py
Exit: 0
Output:
    1662:SETUP_COMMIT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit'

### Call 58

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "pr_check" 2>&1 | grep -E "^E  |passed|failed" | tail -3
Exit: 0
Stages: 1 0 0
Output:
    E         Right contains one more item: 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check --setup *)'
    E         Use -v to get more diff
    1 failed, 663 deselected in 2.55s

### Call 59

Command:
    sed -n 124,140p skills/setup/SKILL.md; wc -l skills/setup/SKILL.md
Exit: 0
Output:
    ## Step 6 — Report and stop

    Start with the three profile answers and what each decided: which optional docs were drafted or left
    out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
    2 asked them, and what each wrote. Then each item and what became of it, what was left at its
    default and why, and anything the human still has to do (a `<` line left in a doc, `gh auth
    login`); after a refresh or a reset, what was taken and what was left in `report` and why. End with
    each commit's subject and short `sha`. When `setup-commit` refused (say why), print the commit for the
    human to run, naming exactly the paths written, `.sdlc/setup.json` among them: the first line
    below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:

    ```
    git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
    git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
    ```

         149 skills/setup/SKILL.md

### Call 60

Command:
    uv run --group dev pytest -q -n 2 tests/test_skills.py tests/test_output_checks.py 2>&1 | grep -E "^E  |passed|failed|FAILED" | tail -8
Exit: 0
Stages: 0 0 0
Output:
    726 passed in 14.49s

### Call 61

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "pr_check or rule" 2>&1 | grep -E "^FAILED|passed|failed" | tail -5
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_skills.py::test_setup_alone_runs_pr_check_for_its_question
    FAILED tests/test_skills.py::test_every_command_a_skill_runs_has_a_rule[sdlc:setup]
    2 failed, 52 passed, 610 deselected in 0.31s

### Call 62

Command:
    sed -n 556,575p docs/REFERENCE.md
Exit: 0
Output:
    merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.
    Then land an ordinary change that sets `land = "pr"`.

    **Its limits:**

    - **A factory train proposes one change at a time.** Each pull request waits for the one before it
      to merge, so a batch takes as many merges on GitHub as it has changes (*A factory landing*,
      above).
    - **GitHub can merge before close folds.** Auto-merge can stay on when somebody with write access
      pushes, so a teammate's commit can merge as it is, and close then refuses the shape. A rule that
      dismisses approvals on a new push (*Dismiss stale pull request approvals when new commits are
      pushed*) leaves time for close to run.
    - **The `Close` commit isn't signed,** nor is the change's own once close folds commits into it, so a
      base branch that requires signed commits won't take them.
    - **A change is numbered before it is proposed,** so two proposed at once can hold the same register
      id. The second is given the next free one, and close says which.

    ### Reviewing a teammate's pull request: `/sdlc:review-pr`

    Where the base branch's `[git] land` is `"pr"`, `/sdlc:review-pr <number or link>`, run from the

### Call 63

Command:
    sed -n 600,625p docs/CONTRIBUTING.md
Exit: 0
Output:
    - `pull(ref, into=None)`: one pull request by its number or its link: `{repo, number, url, author,
      title, body, state, base, head, draft, auto_merge}`, or `{why}` when it can't be read or no remote
      here is its repo's. With `into`, two ref names, it also fetches the head into the first and the
      base branch into the second, and moves no other ref;
    - `review(repo, number, payload)`: post one review under the login, exactly as core rendered it:
      `(url, None)` or `(None, why)`. The one call that reviews;
    - `reviewed(repo, number, marker)`: the login's own review whose body holds `marker`, as
      `(url, None)`, `(None, None)` with none, or `(None, why)`. Core asks before it sends again after
      a post that stopped;
    - `upstream_unavailable()`: why the tracker can't be used here, such as `gh` missing or not logged
      in, or None. Reads no network;
    - `login()`: the login a review posts as, or None when it can't be read. Read once with the pull
      request and again before the post.

    A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
    go through `_intake_tracker()`, which refuses a tracker without it: `intake` (`intake()`,
    `dangling()`), `closes` and ship's `preflight` (`titles()`), `needs-info` (`needs_info()`), and
    `mark-triaged` and `sync` (`mark()`, `open_marks()`, `open_numbers()`, `unmark()`, and
    `closed_by()`). Close is the exception: once a change has landed, its record step marks issues

### Call 64

Command:
    grep -n "flag:" docs/FEATURES.md docs/PROCESS.md | head -5; grep -n "pr-check\|readiness" docs/PROCESS.md | head
Exit: 0
Stages: 0 0
Output:
    docs/FEATURES.md:82:- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (unevaluated). Specified: `guide/process.md`. Depends on: `change`.
    22:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the process and review docs, with tune s

### Call 65

Command:
    uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | grep -E "^E  |passed|failed" | tail -6
Exit: 0
Stages: 0 0 0
Output:
    15 passed in 1.63s

### Call 66

Command:
    sed -n 22p docs/PROCESS.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
      setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, setup-commit, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the

### Call 67

Command:
    git grep -n -i "attribution" -- README.md docs/ guide/ skills/*/SKILL.md plugins/factory/README.md | grep -i "setup\|asks\|asked" | cut -c1-220
Exit: 0
Stages: 0 0 0
Output:
    README.md:68:changes tracked on GitHub or locally. It asks whether Claude's attribution should appear in your
    docs/REFERENCE.md:106:attribution = false                         # unset until setup asks: false hides the agent's lines, true keeps them
    docs/REFERENCE.md:340:- **`false`:** setup merges `"attribution": {"commit": "", "pr": "", "sessionUrl": false}` into
    skills/setup/SKILL.md:128:out, and how changes are numbered and archived. Then the attribution and landing answers, when Step

### Call 68

Command:
    sed -n 95,115p docs/REFERENCE.md; grep -n "^land\b\|land = \|\`land\`" docs/REFERENCE.md | head; grep -n "setup.*readiness\|readiness.*item" docs/FEATURES.md | cut -c1-250 | head -5
Exit: 0
Stages: 1 0 0
Output:
    attribution = false                         # unset until setup asks: false hides the agent's lines, true keeps them
    land = "local"                              # the default: close and release land on the local base branch; "pr" = through a pull request
    push = ["close", "release"]                 # optional: the steps that push main, inside their own approval; unset = both with archive.target github, else []
    nudge_after_changes = 1                     # the default: status says Unpushed once this many closed changes aren't on the remote; 0 = off

    [checks]
    timeout = 300                               # the default: seconds one acceptance check may run, 1 to 1800; read from the base branch

    [cases]
    scope = "./cases scope {base} {checkout}"   # optional, with run: offline and free, the cases a change's diff calls for, as JSON
    107:land = "local"                              # the default: close and release land on the local base branch; "pr" = through a pull request
    173:Through a pull request (`[git] land = "pr"`), that is after GitHub's merge, in the close that finds
    407:it makes its own. With `land = "local"`, or a tracker that reads no pull requests, none is made.
    421:Close reads `land` from the base branch, as it reads the deploy, so the change that sets it lands
    493:Each change closes the way close decides, so the change that sets `land = "pr"` lands locally and
    498:repo's first setup has no `land` on its base branch yet, so it always commits there. After the one
    566:Setup's own commit then sets `land = "pr"`, landing here as every commit before the switch did, and
    1621:land. `status --json` gives the same as `train`: `changes` (`change`, `state`, `step`, `after`,
    1627:branch pushed since shows after a `git fetch`. Where `[git] land = "pr"`, a branch whose pull request
    1732:land it`), a stall (`Stalled at arbitrate for 25 minutes`), a Ready built by hand (`Ready · ship

### Call 69

Command:
    uv run --quiet --script scripts/sdlc.py accept --help | head -12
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

### Call 70

Command:
    uv run --quiet --script scripts/sdlc.py accept 603
Exit: 0
Output:
          "name": "The docs name the landing question",
          "command": "ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)\nprintf '%s' \"$ref\" | grep -qF \"**To switch,** answer \\`pr\\` to \\`/sdlc:setup\\`'s landing question\" &&\nprintf '%s' \"$ref\" | grep -qF 'the register moves first: `/
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "9ae086890a6fe8f27a23549d5ed54c0dbd833eca",
      "problems": [],
      "warnings": [
        "checks.md: ## The docs name the landing question: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ]
    }

### Call 71

Command:
    uv run --quiet --script scripts/sdlc.py accept 603 | grep -E '"passed"|"warnings"|"problems"' -A1 | tail -6
Exit: 0
Stages: 0 0 0
Output:
      "passed": true,
      "timed_out": false,
    --
      "problems": [],
      "warnings": []
    }

### Call 72

Command:
    uv run --group dev ruff format scripts/sdlc.py scripts/closing.py scripts/trackers/github.py tests/test_pull_request.py tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_skills.py tests/conftest.py && uv run --group dev ruff check scripts tests
Exit: 1
Output:
    1 file reformatted, 7 files left unchanged
    E501 Line too long (110 > 100)
        --> scripts/closing.py:5472:101
         |
    5470 |     if not made.stdout.strip():
    5471 |         return _found(name, False, f"{remote} has no {trunk} yet: push it there first, "
    5472 |                       f"`git push -u {remote} {trunk}`, so a pull request has a base to go into")  # fmt: skip
         |                                                                                                     ^^^^^^^^^^
    5473 |     theirs, ours = made.stdout.split()[0], sdlc._git(main, "rev-parse", trunk)
    5474 |     if theirs == ours:
         |

    Found 1 error.

### Call 73

Command:
    uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests && git diff --stat
Exit: 0
Output:
    229 files left unchanged
    All checks passed!
     AGENTS.md                     |   4 +-
     README.md                     |   3 +
     docs/CONTRIBUTING.md          |   9 +-
     docs/PROCESS.md               |   2 +-
     docs/REFERENCE.md             |  27 ++++--
     scripts/closing.py            |  91 ++++++++++++++++++-
     scripts/sdlc.py               |  52 +++++++++--
     scripts/trackers/github.py    |  85 ++++++++++++++++-
     skills/setup/SKILL.md         |  19 ++--
     skills/setup/drafts.md        |  22 +++++
     tests/conftest.py             |  40 ++++++++
     tests/test_pull_request.py    | 207 ++++++++++++++++++++++++++++++++++++++++++
     tests/test_readiness.py       |  45 +++++++++
     tests/test_setup_lifecycle.py |  33 +++++++
     tests/test_skills.py          |  11 ++-
     15 files changed, 610 insertions(+), 40 deletions(-)

### Call 74

Command:
    git diff scripts/closing.py | sed -n 1,200p | grep "^+" | head -110
Exit: 0
Stages: 0 0 0 0
Output:
    +
    +def cmd_pr_check(root: Path, setup: bool = False) -> int:
    +    nothing in either or here. Exit 1 when a prerequisite is unmet, whatever the advice says.
    +
    +    With `setup`, the evidence for setup's landing question as well (603 R5): `facts`
    +    (`_land_facts()`), `recommend` and `recommend_why` (`land_advice()`), and `assumed`. With no
    +    config file, the prerequisites are judged against what a first setup's yes would write, the
    +    GitHub tracker and, with no register file, the register on issues, each named in `assumed`."""
    +    assumed: dict[str, str] = {}
    +    if setup and not (main / sdlc.HOST_DIR / "config.toml").is_file():
    +        assumed["archive.target"] = cfg["archive"]["target"] = "github"
    +        if not sdlc.register_path(sdlc.work_dir(main)).is_file():
    +            assumed["register.backend"] = cfg["register"]["backend"] = "issues"
    +    report = {"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}
    +    if setup:
    +        facts = _land_facts(found, trunk, away, target)
    +        recommend, because = land_advice(facts)
    +        report |= {"facts": facts, "recommend": recommend, "recommend_why": because,
    +                   "assumed": assumed}  # fmt: skip
    +    _emit(report, 0)

### Call 75

Command:
    timeout 90 uv run --quiet --script scripts/sdlc.py pr-check --setup | python3 -c 'import json,sys; d=json.load(sys.stdin); print(json.dumps({k: d[k] for k in ("facts","recommend","recommend_why","assumed")}, indent=1))'
Exit: 0
Stages: 1 0
Output:
    {
     "facts": {
      "requires_pr": false,
      "protected": false,
      "organisation": true,
      "authors": 1,
      "capped": true,
      "why": {},
      "base": "main",
      "days": 90
     },
     "recommend": null,
     "recommend_why": "a full page of commits leaves the team's size unknown",
     "assumed": {}
    }

### Call 76

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 603 2>&1 | tail -25
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 11.220 tests/test_patch_round.py
    remote-gate-time 68.403 tests/test_pr_reading.py
    remote-gate-time 3.643 tests/test_push.py
    remote-gate-time 1.418 tests/test_readiness.py
    remote-gate-time 4.302 tests/test_register_edits.py
    remote-gate-time 31.754 tests/test_register_move.py
    remote-gate-time 6.232 tests/test_registry.py
    remote-gate-time 0.315 tests/test_risk.py
    remote-gate-time 0.905 tests/test_ship_ledger.py
    remote-gate-time 38.898 tests/test_skills.py
    remote-gate-time 0.430 tests/test_spawn_git.py
    remote-gate-time 3.312 tests/test_status.py
    remote-gate-time 5.145 tests/test_suite_shape.py
    remote-gate-time 16.842 tests/test_surface.py
    remote-gate-time 35.500 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_modules.py::test_only_the_backend_opens_the_register_s_file - AssertionError: read and write the register through `register_of()`: {('closing.py', 'cmd_pr_check')}
    Remote gate red (red at gate (1): pytest): run 52019991509
    603-setup-asks-about-pr-landing: the remote gate warns: the gate mirror's Actions budget runs out in about 1.3 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

### Call 77

Command:
    grep -n "def test_only_the_backend_opens_the_register_s_file" -B30 -A25 tests/test_modules.py | grep -v "^--$" | head -80
Exit: 0
Stages: 0 0 0
Output:
    803-        if path != REGISTER_FILE_PY
    804-        for name in _names_the_register(path.read_text(encoding="utf-8"))
    805-    }
    806-    assert not found - set(NAMES_THE_REGISTER), (
    807-        f"read and write the register through `register_of()`: {found - set(NAMES_THE_REGISTER)}"
    808-    )
    809-    assert not set(NAMES_THE_REGISTER) - found, "listed and no longer naming it"
    810-    planted = 'def peek(root):\n    return (root / ".sdlc/work/inbox.md").read_text()\n'
    811-    assert _names_the_register(planted) == {"peek"}, "the control"
    812-
    813-
    814-def test_the_docs_point_to_the_new_modules() -> None:
    815-    """312 R12: AGENTS.md's *Modules loaded by path* names the four modules, and AGENTS.md
    816-    names none of their functions but those `sdlc.py` calls into; CONTRIBUTING.md's Layout has a
    817-    row for each."""
    818-    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    819-    para = agents[agents.index("**Modules loaded by path.**") :]
    820-    para = para[: para.index("\n\n")]
    821-    script = _tree(SDLC_PY)
    822-    layout = (ROOT / "docs" / "CONTRIBUTING.md").read_text(encoding="utf-8")

### Call 78

Command:
    sed -n 700,766p tests/test_modules.py; grep -n "def register_of\|def file_register\|def _has_register\|register_present\|def has_file" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
        ("sdlc.py", "DOC_TEMPLATES"): "the name of the template a new register starts from",
        ("sdlc.py", "register_path"): "the path itself, which the backend and the messages read",
        ("sdlc.py", "cmd_config"): "`config`'s `work.register` key",
        ("sdlc.py", "load_change"): NAMES_IT,
        ("sdlc.py", "analyze"): NAMES_IT,
        ("sdlc.py", "leftover_register"): NAMES_IT,
        ("sdlc.py", "_nits_report"): NAMES_IT,
        ("sdlc.py", "cmd_bugs"): NAMES_IT,
        ("sdlc.py", "cmd_ship"): NAMES_IT,
        ("sdlc.py", "recorded_issues"): NAMES_IT,
        ("sdlc.py", "cmd_ship_question"): NAMES_IT,
        ("sdlc.py", "cmd_register_move"): MOVES_IT,
        ("sdlc.py", "_move_record"): MOVES_IT,
        ("sdlc.py", "next_entry_ids"): HISTORY,
        ("sdlc.py", "retired_entries"): HISTORY,
        ("closing.py", "fix_trailers"): HISTORY,
        ("closing.py", "_replayed_register"): HISTORY,
        ("retro.py", "_register_at"): HISTORY,
        ("retro.py", "_seed_follow"): HISTORY,
    11613:def register_of(root: Path):

### Call 79

Command:
    grep -n "def leftover_register" -A14 scripts/sdlc.py
Exit: 0
Output:
    11624:def leftover_register(root: Path) -> str | None:
    11625-    """With the register on issues, what the base branch's `.sdlc/work/inbox.md` still holds, as
    11626-    one line naming the way on, a move (589 R13); None when it holds no entry (558 R19), as after a
    11627-    move, which removes the file. Never read as the register."""
    11628-    home = main_root(root)
    11629-    trunk = load_config(home)[0]["git"]["base"]
    11630-    try:
    11631-        text = register_file.read(home, f"refs/heads/{trunk}") if trunk else None
    11632-    except (OSError, UnicodeDecodeError):
    11633-        text = None
    11634-    count = len(parse_entries(text or ""))
    11635-    if not count:
    11636-        return None
    11637-    return (
    11638-        f"{trunk}'s {work_rel(home)}/{register_path(work_dir(home)).name} still holds {count} "

### Call 80

Command:
    uv run --group dev ruff format tests/test_modules.py && uv run --group dev pytest -q tests/test_modules.py -k "register_s_file" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    1 file left unchanged
    .                                                                        [100%]
    1 passed, 203 deselected in 0.55s

### Call 81

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 603 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    603-setup-asks-about-pr-landing: the remote gate warns: the gate mirror's Actions budget runs out in about 1.3 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

### Call 82

Command:
    git log --oneline -1 && git status --short | grep -v "runs/"
Exit: 0
Stages: 0 0
Output:
    9ae08689 Close 613-comments-only-where-code-cant-say
     M AGENTS.md
     M README.md
     M docs/CONTRIBUTING.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/setup/SKILL.md
     M skills/setup/drafts.md
     M tests/conftest.py
     M tests/test_modules.py
     M tests/test_pull_request.py
     M tests/test_readiness.py
     M tests/test_setup_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/603-setup-asks-about-pr-landing/

