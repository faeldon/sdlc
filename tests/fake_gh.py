"""The tests' fake `gh` (669): GitHub as a JSON state file, answered by one function, `answer()`,
through two transports.

The `gh` fixture (`conftest.py`) writes a small script to `PATH` that loads this file by path and
calls `answer()` as a process, for code that finds `gh` on `PATH` and for every real child
process; and, unless the test is marked `real_gh`, it stands `stand_in()` in for `Tracker._gh` on
every loaded copy of `sdlc.py`, which calls `answer()` in the test's own process. The state file
named by `FAKE_GH_STATE` is the one store for both. The tests that keep a real process are named
in `REAL_GH_TESTS`, which `test_the_real_gh_set_is_named` holds to their marks.

Standard library alone: the PATH script runs it under whatever `python3` its shebang finds. Not a
test module: imported by name from `conftest.py`.
"""

from __future__ import annotations

import io
import json
import os
import shutil
import subprocess
import threading
import time
import traceback

# The tests that run `gh` as a real process, each marked `@pytest.mark.real_gh`: what only a
# process proves (a limit that kills one, the environment it is given, a `gh` run only by a
# child process) and the two transports compared.
REAL_GH_TESTS = frozenset(
    {
        "test_base_ci.py::test_a_hanging_gh_is_unknown",
        "test_pr_reading.py::test_a_proposal_that_times_out_or_won_t_start_is_unknown",
        "test_pr_reading.py::test_a_failed_reading_is_said_and_kept",
        "test_pr_reading.py::test_every_read_of_a_run_shares_one_limit",
        "test_pr_reading.py::test_a_poll_never_waits_for_github",
        "test_adoption.py::test_a_change_closing_an_issue_lands_with_its_closes_line",
        "test_adoption.py::test_the_plugins_own_pull_request_is_proposed_through_both_handoffs",
        "test_adoption.py::test_the_plugins_own_merged_pull_request_finishes_through_both_handoffs",
        "test_remote_gate.py::test_every_gh_call_names_github_com",
        "test_remote_gate.py::test_a_signal_cancels_and_removes_the_ref",
        "test_fake_gh.py::test_both_transports_answer_alike",
        "test_remote_gate.py::test_the_gate_stub_answers_alike_both_ways",
    }
)

# Each in-process answer holds it from loading the state to saving it: the board reads pull
# requests on a thread of its own. Between processes, the save's replace is all there is.
_LOCK = threading.Lock()
# What an in-process call refused to wait for since the `gh` fixture began, each a line; its
# teardown fails the test while any is here (`check_refusals()`).
REFUSALS: list[str] = []


class _Exit(Exception):
    """`sys.exit(code)`, as the script's `done()` ended the process."""

    def __init__(self, code: int) -> None:
        self.code = code


class Refused(Exception):
    """A call an in-process `gh` can't make: one that would wait. Its text is the call's stderr."""


def refusal(kind: str, what: object) -> str:
    """The stderr of a call refused in-process for waiting on `kind` (`what` its value)."""
    return (
        f"fake gh: in-process, a call that waits ({kind}: {what}) can't time out; mark the test "
        "`@pytest.mark.real_gh` and name it in REAL_GH_TESTS (tests/fake_gh.py)"
    )


def refuse(kind: str, what: object) -> None:
    """The in-process `hang`: record the refusal, and answer it as exit 1."""
    said = refusal(kind, what)
    REFUSALS.append(said)
    raise Refused(said)


def check_refusals(test: str) -> None:
    """The `gh` fixture's teardown: fail `test` while an in-process call refused to wait."""
    if REFUSALS:
        raise AssertionError(
            f"{test}: the fake gh refused {len(REFUSALS)} call(s) that wait, which only a real "
            f"process can time out; mark it `real_gh` and name it in REAL_GH_TESTS:\n"
            + "\n".join(REFUSALS)
        )


def wait(kind: str, what: object) -> None:
    """The process's `hang`, as the script always waited: `sleep` seconds, or while the file
    `hold` names exists, up to 30 seconds."""
    if kind == "sleep":
        time.sleep(float(what))
        return
    for _ in range(3000):
        if not os.path.exists(what):
            break
        time.sleep(0.01)


def _unread() -> str:
    """The input of an in-process call given none: nothing, as an empty stdin gives."""
    return ""


def stand_in(monkeypatch, script, copies) -> None:
    """Answer every `Tracker._gh` call of each copy of `sdlc.py` in `copies` in this process
    while `script`, the fixture's PATH script, is the `gh` that `PATH` finds: each copy's
    `_tracker_module` wrapped, through `monkeypatch`, so a module it loads, now or later, is
    stood in for once and only while its `_gh` is still its own. Loads nothing itself."""
    REFUSALS.clear()
    for copy in copies:
        monkeypatch.setattr(
            copy, "_tracker_module", _loader(monkeypatch, script, copy._tracker_module)
        )


def _loader(monkeypatch, script, load):
    def _tracker_module(name: str):
        mod = load(name)
        tracker = getattr(mod, "Tracker", None)
        own = tracker.__dict__.get("_gh") if isinstance(tracker, type) else None
        if getattr(own, "__globals__", None) is vars(mod):
            monkeypatch.setattr(tracker, "_gh", in_process_gh(mod, own, script))
        return mod

    _tracker_module.__wrapped__ = load
    return _tracker_module


def in_process_gh(mod, own, script):
    """A `Tracker._gh` for tracker module `mod` that answers in this process where `PATH` finds
    `script`, and calls `own` wherever else it would reach: no `gh`, or another one."""
    where = os.path.normcase(os.path.abspath(script))

    def _gh(self, *args, stdin=None, timeout=None) -> subprocess.CompletedProcess:
        # As `subprocess.run` turns each argument into what the process sees, or refuses it.
        argv = [os.fsdecode(os.fspath(a)) for a in args]
        found = shutil.which("gh")
        if not found or os.path.normcase(os.path.abspath(found)) != where:
            return own(self, *args, stdin=stdin, timeout=timeout)
        if stdin is None:
            read = _unread
        else:
            # The bytes `_gh` sends, as the script's `sys.stdin` reads them on POSIX, where the
            # PATH script runs: UTF-8, its newlines untranslated.
            given = stdin.encode("utf-8").decode("utf-8")

            def read() -> str:
                return given

        with _LOCK:
            code, out, err = answer(argv, read, dict(os.environ), refuse)
        return subprocess.CompletedProcess(
            ["gh", *args], code, mod._text(out.encode("utf-8")), mod._text(err.encode("utf-8"))
        )

    _gh.__wrapped__ = own
    return _gh


def answer(args, read_stdin, env, hang) -> tuple[int, str, str]:
    """`gh args` answered from the state file `env["FAKE_GH_STATE"]` names: `(exit, stdout,
    stderr)`, each stream as `print` would have written it. `read_stdin()` gives the call's input,
    and is called only by the calls that take one; `hang(kind, what)` is called where the call
    would wait. An exception is a crash's exit 1 with its traceback, the state unsaved."""
    out, err = io.StringIO(), io.StringIO()
    try:
        _answer(list(args), read_stdin, env, hang, out, err)
    except _Exit as e:
        return e.code, out.getvalue(), err.getvalue()
    except Refused as e:
        err.write(f"{e}\n")
        return 1, out.getvalue(), err.getvalue()
    except Exception:
        err.write(traceback.format_exc())
        return 1, out.getvalue(), err.getvalue()
    return 0, out.getvalue(), err.getvalue()


def _load(path: str) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _answer(args, read_stdin, env, hang, stdout, stderr) -> None:
    path = env["FAKE_GH_STATE"]
    fail = env.get("FAKE_GH_FAIL", "")
    start = int(env.get("FAKE_GH_START", "0"))
    st = _load(path) if os.path.exists(path) else {"issues": [], "calls": []}
    st["calls"].append(args)

    def say(value="") -> None:
        stdout.write(f"{value}\n")

    def warn(value="") -> None:
        stderr.write(f"{value}\n")

    def save():
        # By a replace, so a test that reads the state while a call runs never sees half of it.
        tmp = f"{path}.{os.getpid()}.{threading.get_ident()}"
        with open(tmp, "w", encoding="utf-8", newline="\n") as f:
            json.dump(st, f)
        os.replace(tmp, path)

    def _done(code=0, out=None):
        save()
        if out is not None:
            say(out)
        raise _Exit(code)

    def find(ref):
        for i in st["issues"]:
            if ref in (i["url"], str(i["number"])):
                return i
        return None

    def top():
        return max([start] + [i["number"] for i in st["issues"]])

    def every(flag):
        return [args[k + 1] for k, a in enumerate(args) if a == flag]

    def said(body, url=None):
        # A comment as gh gives it: who wrote it and when, the clock one tick per comment, and,
        # on an issue, its URL with its database id and the author's association (558).
        st["clock"] = st.get("clock", 0) + 1
        who = env.get("FAKE_GH_USER", "me")
        out = {
            "body": body,
            "author": {"login": who},
            "createdAt": f"2026-10-26T00:{st['clock']:04d}",
        }
        if url:
            out["url"] = f"{url}#issuecomment-{1000 + st['clock']}"
            out["authorAssociation"] = env.get("FAKE_GH_ASSOC", "OWNER")
        return out

    # FAKE_GH_FAIL_AFTER=n: the nth call that writes does its write, then fails, as a network
    # that drops GitHub's answer would (558).
    writes = ("issue create", "issue edit", "issue comment", "issue close")
    if " ".join(args[:2]) in writes or (args[:1] == ["api"] and "--method" in args):
        st["writes"] = st.get("writes", 0) + 1
        fail_now = st["writes"] == int(env.get("FAKE_GH_FAIL_AFTER") or 0)
    else:
        fail_now = False

    def done(code=0, out=None):
        if fail_now and code == 0:
            save()
            warn("boom: the answer was lost")
            raise _Exit(1)
        _done(code, out)

    def shaped(i, keys):
        # The fields in gh's shapes: objects and connections, not what the state keeps.
        out = {k: i.get(k) for k in keys}
        if "author" in out:
            out["author"] = {"login": i.get("author") or "me"}
        if "parent" in out:
            out["parent"] = {"number": i["parent"]} if i.get("parent") else None
        if "subIssues" in out:
            kids = [{"number": x["number"]} for x in st["issues"] if x.get("parent") == i["number"]]
            out["subIssues"] = {"nodes": kids, "totalCount": len(kids)}
        if "comments" in out:
            out["comments"] = i.get("comments") or []
        if "stateReason" in out:
            # As GitHub words why an issue closed (590).
            out["stateReason"] = {"not planned": "NOT_PLANNED", "completed": "COMPLETED"}.get(
                i.get("reason"), i.get("stateReason")
            )
        return out

    def pr_fails(what):
        # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
        if what in env.get("FAKE_GH_FAIL_PR", "").split(","):
            warn("boom")
            return True
        return False

    def pr_waits():
        # A `pr` call hangs while the file FAKE_GH_HOLD_PR names exists (536), its call kept
        # first, so one killed by a timeout is still counted; then it answers from the state as
        # it is by then.
        nonlocal st
        held = env.get("FAKE_GH_HOLD_PR")
        if not held or not os.path.exists(held):
            return
        save()
        hang("hold", held)
        st = _load(path)

    def pr_shape(p):
        # An open pull request's head is the branch as the remote holds it now.
        bare = env.get("FAKE_GH_REMOTE")
        if bare and p["state"] == "OPEN":
            ref = "refs/heads/" + p["headRefName"]
            seen = subprocess.run(
                ["git", "-C", bare, "rev-parse", "--verify", "-q", ref],
                capture_output=True, encoding="utf-8",
            )  # fmt: skip
            p["headRefOid"] = seen.stdout.strip() or p["headRefOid"]
        return p

    if fail and args[:2] == ["issue", fail]:
        warn("boom")
        done(1)
    # FAKE_GH_FAIL=all fails every call, as a signed-out gh or a dead network would (590).
    if fail == "all":
        warn("boom: gh can't reach GitHub")
        done(1)
    # An edit carrying this flag fails, as GitHub refuses one field and not the rest.
    flag = env.get("FAKE_GH_FAIL_FLAG", "")
    if flag and args[:2] == ["issue", "edit"] and flag in args:
        warn(f"refused {flag}: missing required scopes [project]")
        done(1)
    if args[0] == "label":
        done()
    if args[:2] == ["run", "list"]:
        # The workflow runs the state holds, as `gh run list --json` gives them; the tracker
        # keeps only the tip's own. FAKE_GH_SLEEP hangs first, as a slow network does.
        sleep = float(env.get("FAKE_GH_SLEEP") or 0)
        if sleep > 0:
            hang("sleep", sleep)
        if fail == "run":
            warn("boom")
            done(1)
        done(out=st["runs"] if isinstance(st.get("runs"), str) else json.dumps(st.get("runs", [])))
    if args[:2] == ["auth", "token"]:
        done(1 if env.get("FAKE_GH_NOAUTH") else 0, out="token")
    if args[:3] == ["config", "get", "user"]:
        # The login `gh` keeps for a host, read from its own config (797); FAKE_GH_FAIL_CONFIG
        # fails the read.
        if env.get("FAKE_GH_FAIL_CONFIG"):
            warn("boom")
            done(1)
        done(out=env.get("FAKE_GH_USER", "me"))
    if args[:2] == ["api", "user"]:
        done(out=env.get("FAKE_GH_USER", "me"))
    if args[:2] == ["api", "graphql"]:
        # What the repo allows (527), and auto-merge turned on, each as GitHub answers it.
        asked = " ".join(args)
        if "autoMergeAllowed" in asked:
            if pr_fails("settings"):
                done(1)
            if env.get("FAKE_GH_SIGNED_OUT"):
                warn("To get started with GitHub CLI, please run:  gh auth login")
                done(4)
            allowed = {"rebaseMergeAllowed": True, "squashMergeAllowed": False,
                       "mergeCommitAllowed": False, "autoMergeAllowed": True,
                       "deleteBranchOnMerge": True}  # fmt: skip
            if "nameWithOwner" in asked:
                allowed["nameWithOwner"] = "acme/reopen-drafts"
            done(out=json.dumps({"data": {"repository": {**allowed, **st.get("allows", {})}}}))
        if "enablePullRequestAutoMerge" in asked:
            refused = st.get("auto_refused")
            if refused:
                warn(f"gh: {refused}")
                done(1, out=json.dumps({"data": None, "errors": [{"message": refused}]}))
            one = next(p for p in st["prs"] if f"id={p['id']}" in args)
            wanted = next((a[5:] for a in args if a.startswith("head=")), None)
            if "expectedHeadOid" in asked and pr_shape(one)["headRefOid"] not in (None, wanted):
                warn("gh: Head sha didn't match expected head oid.")
                done(1)
            one["autoMergeRequest"] = {"mergeMethod": "REBASE" if "REBASE" in asked else "?"}
            done(out="{}")
    if args[:3] == ["api", "-X", "PATCH"] and args[3].startswith("repos/"):
        # A repo setting changed (782 R8), on the repo the path names (794 R6): `patch` in the
        # state `refused` as GitHub refuses one below admin, `ignored` taken and not applied; else
        # each `-F key=true` set.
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
            )
        if pr_fails("review"):
            done(1)
        sent = json.loads(read_stdin())
        url = f"{page}#pullrequestreview-{len(held) + 1}"
        held.append({"user": env.get("FAKE_GH_USER", "me"), "body": sent["body"], "url": url,
                     "sent": sent})  # fmt: skip
        if pr_fails("review-sent"):
            done(1)
        done(out=json.dumps({"html_url": url}))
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
        # another.
        if fail == "comments":
            warn("boom")
            done(1)
        asked = next(a for a in args if "/issues/comments?" in a)
        query = dict(q.split("=", 1) for q in asked.partition("?")[2].split("&") if "=" in q)
        rows = []
        for i in st["issues"]:
            for c in i.get("comments") or []:
                if "#issuecomment-" not in (c.get("url") or ""):
                    continue
                rows.append({
                    "id": int(c["url"].rsplit("-", 1)[1]), "html_url": c["url"],
                    "issue_url": f"https://api.github.com/repos/o/r/issues/{i['number']}",
                    "user": {"login": (c.get("author") or {}).get("login")},
                    "author_association": c.get("authorAssociation") or "NONE",
                    "body": c.get("body") or "", "created_at": c.get("createdAt"),
                    "updated_at": c.get("updatedAt") or c.get("createdAt"),
                })  # fmt: skip
        if query.get("since"):
            rows = [r for r in rows if (r["updated_at"] or "") >= query["since"]]
        rows.sort(key=lambda r: r["id"])
        size = int(env.get("FAKE_GH_PAGE") or 100)
        pages = [rows[k : k + size] for k in range(0, len(rows), size)] or [[]]
        done(out="".join(json.dumps(page) for page in pages))
    land = st.get("land", {})
    if args[0] == "api" and "/rules/branches/" in args[1]:
        # What the landing question reads (603), each from the state's `land` as GitHub answers
        # it: the rules active on a branch, a list anyone who can read the repo may see; ...
        if land.get("rules") == "fail":
            warn("gh: boom (HTTP 500)")
            done(1)
        done(out=json.dumps(land.get("rules", [])))
    if args[0] == "api" and args[1].endswith("/protection/required_pull_request_reviews"):
        # ... classic protection's pull request reviews, which GitHub shows only to an admin; ...
        reviews = land.get("reviews", "off")
        if reviews == "on":
            done(out=json.dumps({"required_approving_review_count": 1}))
        if isinstance(reviews, dict):
            done(out=json.dumps(reviews))
        words = {"off": "Required pull request reviews not enabled", "denied": "Not Found"}[reviews]
        warn(f"gh: {words} (HTTP 404)")
        done(1, out=json.dumps({"message": words, "status": "404"}))
    if args[0] == "api" and args[1].endswith("/protection/required_status_checks"):
        # ... classic protection's required checks, admin only too (708 R12); ...
        checks = land.get("status_checks", "off")
        if isinstance(checks, dict):
            done(out=json.dumps(checks))
        words = {"off": "Required status checks not enabled", "denied": "Not Found"}[checks]
        warn(f"gh: {words} (HTTP 404)")
        done(1, out=json.dumps({"message": words, "status": "404"}))
    if args[0] == "api" and "/branches/" in args[1]:
        # ... the branch, `missing` where GitHub has no such branch yet; ...
        branch = land.get("branch", "unprotected")
        if branch in ("missing", "fail"):
            words = "Branch not found (HTTP 404)" if branch == "missing" else "boom (HTTP 500)"
            warn(f"gh: {words}")
            done(1)
        done(
            out=json.dumps({"name": args[1].rsplit("/", 1)[1], "protected": branch == "protected"})
        )
    if args[0] == "api" and "/commits?" in args[1]:
        # ... and its commits, newest first, the `page` asked for (the first unless named), a
        # page at most; `empty` as GitHub answers an empty repo.
        commits = land.get("commits", [])
        if commits in ("empty", "fail"):
            words = (
                "Git Repository is empty. (HTTP 409)" if commits == "empty" else "boom (HTTP 500)"
            )
            warn(f"gh: {words}")
            done(1)
        query = dict(q.split("=", 1) for q in args[1].partition("?")[2].split("&") if "=" in q)
        rows = [{"sha": f"{k:040x}", "author": {"login": c["login"]} if c.get("login") else None,
                 "commit": {"author": {"email": c.get("email", "")}}}
                for k, c in enumerate(commits)]  # fmt: skip
        size, page = int(query.get("per_page", 30)), int(query.get("page", 1))
        done(out=json.dumps(rows[(page - 1) * size : page * size]))
    if args[0] == "api":
        # Lists from the state, as the `--jq` the tracker passes would leave them.
        for kind in ("milestones", "assignees"):
            if f"/{kind}" in args[1]:
                done(out=json.dumps(st.get(kind, [])))
        done(out=str(top()))
    if args[:2] == ["repo", "view"]:
        if "defaultBranchRef" in args:
            if fail == "repo":
                warn("boom")
                done(1)
            name = env.get("FAKE_GH_DEFAULT", "main")
            done(out=json.dumps({"defaultBranchRef": {"name": name}}))
        if "isInOrganization" in args:
            if land.get("org") == "fail":
                warn("boom")
                done(1)
            done(out=json.dumps({"isInOrganization": land.get("org", False)}))
        if "viewerPermission" in args:
            # The signed-in account's role (682), as GitHub names it, `role` in the state;
            # `fail`, `signed out` and `not json` answer as a broken call would.
            role = st.get("role", "ADMIN")
            if role == "fail":
                warn("boom")
                done(1)
            if role == "signed out":
                warn("To get started with GitHub CLI, please run:  gh auth login")
                done(4)
            done(out="nope" if role == "not json" else json.dumps({"viewerPermission": role}))
        done(out="o")
    if args[:2] == ["project", "list"]:
        if fail == "project":
            warn(
                "error: your authentication token is missing required scopes [read:project]\n"
                "To request it, run:  gh auth refresh -s read:project"
            )
            done(1)
        done(out=json.dumps(st.get("projects", [])))
    if args[:2] == ["issue", "list"]:
        keys = ["number", "title", "url", "state"]
        if "--json" in args:
            keys = args[args.index("--json") + 1].split(",")
        wanted = args[args.index("--state") + 1] if "--state" in args else "all"
        # FAKE_GH_LAG: a listing that lags every write, as GitHub's search index can (587): while
        # it is set, the issues as the first listing under it found them.
        issues = st["issues"]
        if env.get("FAKE_GH_LAG"):
            issues = st.setdefault("lagged", json.loads(json.dumps(st["issues"])))
        found = [i for i in issues if wanted == "all" or i["state"] == wanted.upper()]
        for name in every("--label"):
            found = [i for i in found if name in [lb["name"] for lb in i["labels"]]]
        if "--limit" in args:
            found = found[: int(args[args.index("--limit") + 1])]
        done(out=json.dumps([shaped(i, keys) for i in found]))
    if args[:2] == ["issue", "create"]:
        n = top() + 1
        url = f"https://github.com/o/r/issues/{n}"
        st["issues"].append({
            "number": n, "title": args[args.index("--title") + 1], "url": url, "state": "OPEN",
            "labels": [{"name": name} for name in every("--label")], "body": read_stdin(),
            "comments": [], "reason": None, "assignees": every("--assignee"), "blockedBy": [],
        })  # fmt: skip
        done(out=url)
    if args[:2] == ["issue", "edit"]:
        i = find(args[2])
        if "--body-file" in args:
            i["body"] = read_stdin()
        if "--title" in args:
            i["title"] = args[args.index("--title") + 1]
        names = [lb["name"] for lb in i["labels"]]
        names = [x for x in names if x not in every("--remove-label")] + every("--add-label")
        i["labels"] = [{"name": x} for x in names]
        links = i.setdefault("blockedBy", [])
        links[:] = [x for x in links if str(x) not in every("--remove-blocked-by")]
        links += [int(x) for x in every("--add-blocked-by")]
        if "--remove-parent" in args:
            i["parent"] = None
        if "--parent" in args:
            if i.get("parent"):
                warn("issue already has a parent")
                done(1)
            i["parent"] = int(args[args.index("--parent") + 1])
        if "--milestone" in args:
            i["milestone"] = args[args.index("--milestone") + 1]
        if "--remove-milestone" in args:
            i["milestone"] = None
        for field, noun in (("projects", "project"), ("assignees", "assignee")):
            have = [x for x in i.get(field) or [] if x not in every(f"--remove-{noun}")]
            i[field] = have + [x for x in every(f"--add-{noun}") if x not in have]
        done()
    if args[0] == "pr":
        pr_waits()
        prs = st.setdefault("prs", [])
        if pr_fails(args[1]):
            done(1)
        if args[1] == "list":
            found = [p for p in prs if p["state"] == "OPEN"]
            if "--head" in args:
                found = [p for p in found if p["headRefName"] == args[args.index("--head") + 1]]
            else:
                # Newest first, as gh lists them, of the one base asked for.
                want = args[args.index("--base") + 1]
                found = [p for p in reversed(found) if p["baseRefName"] == want]
                found = found[: int(args[args.index("--limit") + 1])]
            done(out=json.dumps([pr_shape(p) for p in found]))
        if args[1] == "create":
            n = top() + len(prs) + 1000
            head = args[args.index("--head") + 1]
            if any(p["headRefName"] == head and p["state"] == "OPEN" for p in prs):
                warn(f"a pull request for branch {head} already exists")
                done(1)
            url = f"https://github.com/o/r/pull/{n}"
            prs.append({
                "number": n, "id": f"PR_{n}", "url": url, "state": "OPEN", "headRefName": head,
                "baseRefName": args[args.index("--base") + 1], "isCrossRepository": False,
                "title": args[args.index("--title") + 1], "body": read_stdin(),
                "headRefOid": None, "mergeCommit": None, "latestReviews": [], "comments": [],
                "statusCheckRollup": [], "mergeable": "MERGEABLE", "autoMergeRequest": None,
            })  # fmt: skip
            done(out=url)
        one = next((p for p in prs if args[2] in (str(p["number"]), p["url"])), None) or next(
            (p for p in reversed(prs) if p["headRefName"] == args[2]), None
        )
        if one is None:
            warn("no pull requests found")
            done(1)
        if args[1] == "view":
            done(out=json.dumps(pr_shape(one)))
        if args[1] == "edit":
            one["body"] = read_stdin()
            one["title"] = args[args.index("--title") + 1]
            done(out=one["url"])
        if args[1] == "close":
            one["state"] = "CLOSED"
            one["comments"].append(args[args.index("--comment") + 1])
            done()
    if args[:2] == ["issue", "comment"]:
        i = find(args[2])
        i["comments"].append(said(read_stdin(), i["url"]))
        done(out=i["comments"][-1]["url"])
    if args[:2] == ["issue", "close"]:
        i = find(args[2])
        i["state"], i["reason"] = "CLOSED", args[args.index("--reason") + 1]
        if "--comment" in args:
            i["comments"].append(said(args[args.index("--comment") + 1]))
        done()
    if args[:2] == ["issue", "view"]:
        i = find(args[2])
        # FAKE_GH_FAIL=view: an issue that can't be read directly (783).
        if i is None or fail == "view":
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
