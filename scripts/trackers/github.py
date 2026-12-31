"""The GitHub tracker: every call to `gh` the plugin makes.

One issue per change, labelled `sdlc` and marked `<!-- sdlc:... -->` in its body, and numbered by
it: /sdlc:intent opens the issue and the change takes its number.
`sync` rewrites it from the change's artifacts after each stage's approval: the body, the
`tier:`/`stage:`/`impact:` labels, and a blocked-by link for each id in `depends_on`. Close
renders it a last time, labels it `landed`, and reads it back before the folder goes; the Close
commit says `Closes #N`, so GitHub closes the issue when that commit reaches the default branch.
Where the default branch isn't the base branch close lands on (`change["base"]`), close closes it
itself.

Loaded by path from `sdlc.py` (`tracker()`), only when `archive.target = "github"`, and by
`upstream_tracker()`, whatever the target, to file a bug on the plugin's own repo. It also reads a
teammate's pull request and posts the review the person said yes to (`pull()`, `review()`,
`reviewed()`, for `scripts/pull_review.py`), and, for the retrospective, every issue comment
edited since a time (`register_history()`) and the changes dropped through a pull request, each a
closed `stage: dropped` issue (`dropped_issues()`), and, for setup's landing question, whether the
base branch requires pull requests, who owns the repo and who commits to it (`land_facts()`),
and, for close's direct landing (682), the signed-in account's role on the repo (`permission()`),
reads alone; and, for setup alone, turns on "Allow auto-merge" in the repo setup's yes named
(`allow_auto_merge()`, 782, 794), the one repo setting it changes. It never
imports `sdlc.py` and never reads `work/` or `.sdlc/`: what it needs crosses as a `change` dict.
Only the stdlib and the script's PEP 723 dependencies are available here.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from urllib.parse import quote, urlsplit

ARCHIVE_LABEL = "sdlc"
DESCRIPTION = "A change tracked by the sdlc plugin"
# Archived on the local base branch, open until its Close commit reaches the default branch. Never
# one of the labels `_reconcile()` manages, so nothing removes it.
LANDED = "landed"
# An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
# that closed it; and one waiting on its author for more detail. Neither is ever managed by sync.
TRIAGED = "triaged"
NEEDS_INFO = "needs-info"
NEEDS_INFO_MARKER = "<!-- sdlc:needs-info -->"
# The labels a holder of the register on issues carries (558), and a retired seed's in their place:
# core's `register_github.py` chooses them; intake passes over every one.
SEED_LABELS = ("sdlc:idea", "sdlc:bug", "sdlc:nit", "sdlc:retired")
# One colour per group, so a list of issues reads by group at a glance.
COLOURS = {
    ARCHIVE_LABEL: "C5DEF5", "tier": "5319E7", "stage": "FBCA04", "impact": "D93F0B",
    LANDED: "0E8A16", TRIAGED: "BFD4F2", NEEDS_INFO: "D876E3",
}  # fmt: skip
# A comment holding an overflowed artifact opens `<!-- sdlc:NNN-slug:spec.md -->`. A rerun skips
# one already posted, so nothing is posted twice.
COMMENT_RE = re.compile(r"^<!-- sdlc:[^:]+:(\S+) -->$")
# The lines `_closing()` and `archive()` write on a Close commit, read back by `closed_by()`.
CLOSING_RE = re.compile(r"^Closes #(\d+)", re.M)
# An issue as GitHub reads one in text: its URL, `owner/repo#12`, `#12` or `GH-12`.
REFERENCE = (
    r"\\?(?:(?:https?://)?[\w.:-]+/[\w.-]+/[\w.-]+/(?:issues|pull)/[0-9]+(?:[?#][\w=&%-]*)?"
    r"|[\w.-]+/[\w.-]+#[0-9]+|(?:#|gh-)[0-9]+)(?![a-z0-9])"
)
# One already in backticks, which `defused()` leaves alone, or a closing keyword, what stands after
# it, and the reference right behind (532). Between them it takes white space, a colon, markdown's
# marks, an HTML tag or entity, a list's markers at a line start, each with a task's box after it or
# none (556), and a link's text before a URL (547), and it errs towards a match: that costs a pair
# of backticks, where a miss closes somebody's issue. A `*` marker is one of markdown's marks
# already, so it is named only with a box: named alone too, a run of them would match in many ways,
# slowly.
TASK_BOX = r"[ \t]+\[[ xX]\](?=\s)"
LIST_MARKERS = (
    rf"[\r\n](?:[ \t>*]*(?:(?:[-+]|[0-9]{{1,9}}[.)])(?:{TASK_BOX}|(?=\s))|\*{TASK_BOX}))+"
)
ENTITY = r"&(?:[a-z][a-z0-9]*|#[0-9]+|#x[0-9a-f]+);"
LINK_TEXT = r"\[(?:[^\[\]]|\[[^\[\]]*\])*\]\((?=\s*<?https?://)"
CLOSING_PAIR_RE = re.compile(
    rf"`{REFERENCE}`"
    r"|((?<![a-z0-9])(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)(?![a-z0-9])"
    rf"(?:\\?[\s:*_~\[(<>]|<[/!a-z][^<>]*>|{LIST_MARKERS}|{ENTITY}|{LINK_TEXT})+)({REFERENCE})",
    re.I,
)
# A workflow run's conclusions that make CI red: a clear failure, and a workflow that failed to
# start. A cancelled, neutral or skipped run, or one awaiting approval, is not one. Core's copy is
# `CI_FAILED`, pinned by `tests/test_base_ci.py`.
CI_RED = ("failure", "timed_out", "startup_failure")
CI_FIELDS = "databaseId,workflowName,status,conclusion,url,headSha"
CI_LIMIT = 50
# A remote ssh reaches, `ssh://[user@]host[:port]/path` or git's `[user@]host:path`: its host and
# its path. A host never starts with a dash, so ssh can't read one as an option.
SSH_URL_RE = re.compile(
    r"(?:ssh://(?:[^@/]*@)?(?P<host>\w[\w.-]*)(?::\d+)?/+"
    r"|(?:[^@/:]+@)?(?P<alias>\w[\w.-]*):(?!//)/*)(?P<path>.+)"
)
SSH_TIMEOUT = 5
# A repo's path in a remote, `owner/name`, and a remote whose URL says github.com itself.
REPO_PATH = r"(?P<repo>[^/\s]+/[^/\s]+?)(?:\.git)?/?"
GITHUB_URL_RE = re.compile(rf"(?<![\w-])github\.com(?::\d+)?[:/]+{REPO_PATH}\Z", re.I)
# The hosts an alias's `ssh -G` hostname may name to be GitHub's: its own, and its port-443 one.
GITHUB_SSH_HOSTS = ("github.com", "ssh.github.com")


# A pull request as `proposal()` reads it (527).
PR_FIELDS = (
    "number,url,state,headRefOid,mergeCommit,latestReviews,statusCheckRollup,mergeable,"
    "autoMergeRequest,reviewDecision,mergeStateStatus"
)
# A pull request as `pull()` reads it, to review it (537).
PULL_FIELDS = "number,url,state,title,body,author,baseRefName,headRefOid,isDraft,autoMergeRequest"
# And as `open_proposals()` lists the open ones (536), with who wrote each and whether it is a
# draft (784).
PR_LISTED = f"{PR_FIELDS},headRefName,title,isCrossRepository,author,isDraft"
# The tokens `gh` takes from the environment over the login it keeps (797): for github.com and
# its tenancies, and for a server of the host's own.
# https://cli.github.com/manual/gh_help_environment
HOST_TOKENS = ("GH_TOKEN", "GITHUB_TOKEN")
SERVER_TOKENS = ("GH_ENTERPRISE_TOKEN", "GITHUB_ENTERPRISE_TOKEN")
# What the repo allows, each `proposal(None)` key by GitHub's name for it.
ALLOWS = {
    "rebase": "rebaseMergeAllowed", "squash": "squashMergeAllowed",
    "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
    "delete_branch": "deleteBranchOnMerge",
}  # fmt: skip
ALLOWS_QUERY = (
    "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
    + " ".join(ALLOWS.values())
    + " nameWithOwner } }"
)
# Auto-merge by rebase, asked for by the mutation and never by `gh`'s own merge command, which
# merges at once a pull request nothing blocks. The mutation refuses such a one instead, and one
# whose head isn't the commit named, which somebody pushed since.
AUTO_MERGE = (
    "mutation($id: ID!, $head: GitObjectID) { enablePullRequestAutoMerge(input: "
    "{pullRequestId: $id, expectedHeadOid: $head, mergeMethod: REBASE}) { clientMutationId } }"
)
# How many of the base branch's commits `land_facts()` reads a page, GitHub's largest, and at
# most how many pages, so a long history is ten reads at worst.
LAND_PAGE = 100
LAND_PAGES = 10
# The roles GitHub gives an account on a repo (682), as `viewerPermission` names them, lowest first.
ROLES = ("READ", "TRIAGE", "WRITE", "MAINTAIN", "ADMIN")
# A check's or a commit status's words that are not a pass: still going, and failed.
PR_PENDING = ("PENDING", "EXPECTED")
PR_PASSED = ("SUCCESS", "NEUTRAL", "SKIPPED")


def check_runs(rollup: list[dict]) -> dict[str, str]:
    """Each check in GitHub's rollup by its name, a check run's `name` and a commit status's
    `context`, as one word by `checks_state()`'s rule over every entry of that name (708 R6).
    Pure."""
    named: dict[str, list[dict]] = {}
    for one in rollup:
        name = one.get("context") if one.get("state") else one.get("name")
        if isinstance(name, str) and name:
            named.setdefault(name, []).append(one)
    return {name: checks_state(entries) for name, entries in named.items()}


# The longest address `check_links()` keeps (688).
LINK_MAX = 500


def safe_link(value: object) -> str | None:
    """`value` when it is a plain `https://` address of at most `LINK_MAX` characters, with no
    whitespace or control character, else None (688): a link goes into a gate record an agent
    reads, where it must never add a line. `landing._safe_link()` is its copy. Pure."""
    if not isinstance(value, str) or not value.startswith("https://") or len(value) > LINK_MAX:
        return None
    if any(c.isspace() or not c.isprintable() for c in value):
        return None
    return value


def check_links(rollup: list[dict]) -> dict[str, str]:
    """Each failing check's own address by its name (688): from the first entry of that name that
    failed by `checks_state()`'s rule, a check run's `detailsUrl` or a commit status's
    `targetUrl`, kept only as `safe_link()` allows. A check that isn't failing has none. Pure."""
    links: dict[str, str] = {}
    for name, word in check_runs(rollup).items():
        if word != "failing":
            continue
        for one in rollup:
            status = bool(one.get("state"))
            if (one.get("context") if status else one.get("name")) != name:
                continue
            if checks_state([one]) == "failing":
                link = safe_link(one.get("targetUrl") if status else one.get("detailsUrl"))
                if link:
                    links[name] = link
                break
    return links


def ruled_checks(rules: object) -> set[str]:
    """The checks a branch's rulesets require (708 R12): each `context` of every
    `required_status_checks` rule in GitHub's list of the rules on a branch. Pure."""
    found = set()
    for rule in rules if isinstance(rules, list) else []:
        if not isinstance(rule, dict) or rule.get("type") != "required_status_checks":
            continue
        for one in (rule.get("parameters") or {}).get("required_status_checks") or []:
            if isinstance(one, dict) and isinstance(one.get("context"), str):
                found.add(one["context"])
    return found


def _count(value: object) -> int:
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


def protected_checks(protection: object) -> set[str]:
    """The checks classic branch protection requires (708 R12), from its `required_status_checks`:
    its `contexts` and each of its `checks` by `context`. Pure."""
    if not isinstance(protection, dict):
        return set()
    found = {c for c in protection.get("contexts") or [] if isinstance(c, str)}
    return found | {
        c["context"]
        for c in protection.get("checks") or []
        if isinstance(c, dict) and isinstance(c.get("context"), str)
    }


def checks_state(rollup: list[dict]) -> str:
    """A pull request's checks in one word, `failing`, `pending`, `passing` or `none`, from
    GitHub's rollup, where a check run says `status` and `conclusion` and a commit status says
    `state`. Pure, so it is tested on every platform."""
    said = []
    for one in rollup:
        if one.get("state"):
            said.append(one["state"])
        else:
            said.append(one.get("conclusion") if one.get("status") == "COMPLETED" else "PENDING")
    if not said:
        return "none"
    if any(s not in (*PR_PENDING, *PR_PASSED) for s in said):
        return "failing"
    return "pending" if any(s in PR_PENDING for s in said) else "passing"


def proposal_of(pr: dict) -> dict:
    """One pull request, from GitHub's own fields to what `proposal()` says of it, for that call
    and the listing alike, so the two can't disagree. Where the repo requires no review GitHub gives
    no decision, and the reviews themselves decide. Pure."""
    auto = (pr.get("autoMergeRequest") or {}).get("mergeMethod")
    reviews = [r.get("state") for r in pr.get("latestReviews") or []]
    decision = pr.get("reviewDecision")
    refused = decision == "CHANGES_REQUESTED" if decision else "CHANGES_REQUESTED" in reviews
    approved = decision == "APPROVED" if decision else "APPROVED" in reviews and not refused
    return {
        "number": pr["number"],
        "url": pr["url"],
        "state": str(pr["state"]).lower(),
        "head": pr.get("headRefOid"),
        "sha": (pr.get("mergeCommit") or {}).get("oid"),
        "approvals": reviews.count("APPROVED"),
        "approved": approved,
        "changes_requested": refused,
        "checks": checks_state(pr.get("statusCheckRollup") or []),
        "check_runs": check_runs(pr.get("statusCheckRollup") or []),
        "check_links": check_links(pr.get("statusCheckRollup") or []),
        "mergeable": str(pr.get("mergeable") or "unknown").lower(),
        "behind": pr.get("mergeStateStatus") == "BEHIND",
        "auto_merge": auto == "REBASE",
        "why": f"auto-merge is on with {auto}, not REBASE" if auto not in (None, "REBASE")
        else None,
    }  # fmt: skip


def listed_of(pr: dict) -> dict:
    """One listed pull request (784): `proposal_of()`'s reading with its `branch` and `title`,
    whether it is from a `fork`, its `author`'s login and whether that is a `bot`'s, whether it is a
    `draft`, whether a required review is still to come (`review_required`), and the method its
    auto-merge is on by (`auto_method`), which `auto_merge` names only when it is a rebase. Pure."""
    author = pr.get("author") if isinstance(pr.get("author"), dict) else {}
    login = author.get("login") if isinstance(author.get("login"), str) else None
    bot = author.get("is_bot") is True or bool(
        login and (login.startswith("app/") or login.endswith("[bot]"))
    )
    return {
        **proposal_of(pr), "branch": pr.get("headRefName"), "title": pr.get("title"),
        "fork": bool(pr.get("isCrossRepository")), "author": login, "bot": bot,
        "draft": bool(pr.get("isDraft")),
        "review_required": pr.get("reviewDecision") == "REVIEW_REQUIRED",
        "auto_method": (pr.get("autoMergeRequest") or {}).get("mergeMethod"),
    }  # fmt: skip


def ci_state(runs: list[dict]) -> tuple[str, str | None]:
    """(state, why) for a commit's workflow runs: `red` when a completed run concluded in
    `CI_RED`, else `pending` while one hasn't completed, else `green`; `unknown`, with why, when
    there are none. Pure, so it is tested on every platform."""
    if not runs:
        return "unknown", "no workflow run on this commit"
    done = [r for r in runs if r.get("status") == "completed"]
    if any(r.get("conclusion") in CI_RED for r in done):
        return "red", None
    return ("pending" if len(done) < len(runs) else "green"), None


def json_arrays(text: str) -> list:
    """The JSON arrays `text` holds one after another, as `gh api --paginate` prints a list's
    pages, joined into one list; raises `ValueError` on anything else."""
    decoder, at, out = json.JSONDecoder(), 0, []
    while True:
        while at < len(text) and text[at].isspace():
            at += 1
        if at == len(text):
            return out
        page, at = decoder.raw_decode(text, at)
        if not isinstance(page, list):
            raise ValueError("a page that isn't a list")
        out += page


def _text(data: bytes) -> str:
    """`gh`'s output as text mode reads it: UTF-8, with universal newlines."""
    return data.decode("utf-8").replace("\r\n", "\n").replace("\r", "\n")


def _url(made: subprocess.CompletedProcess) -> str:
    return made.stdout.strip().splitlines()[-1] if made.returncode == 0 and made.stdout else ""


class Tracker:
    numbers = True

    def __init__(self, home: Path, cfg: dict) -> None:
        self.home = home
        self.cfg = cfg
        # Set by `archive()`: the line the Close commit carries so GitHub closes the issue on the
        # push, or why close closed it itself.
        self.closes: str | None = None
        self.closed_because: str | None = None
        # Set by `archive()`: each issue on the change's `closes:` line it couldn't close or let go.
        self.closes_errors: list[str] = []
        # Each host `_ssh_host()` has asked ssh about, and what it said.
        self._ssh_hosts: dict[str, str] = {}

    # ------------------------------------------------------------ plumbing

    def _gh(
        self, *args: str, stdin: str | None = None, timeout: float | None = None
    ) -> subprocess.CompletedProcess:
        """Run `gh` with `stdin` as its input, its output read back as `str`. The input goes as
        bytes: a text-mode stdin on Windows writes each `\\n` as `\\r\\n`, which would turn a
        filer's own `\\r\\n` (`adopt()`) into `\\r\\r\\n`. The output is decoded as text mode
        would, a `\\r\\n` or a lone `\\r` read as `\\n`, so no caller sees a difference."""
        ran = subprocess.run(
            ["gh", *args],
            cwd=self.home,
            capture_output=True,
            input=None if stdin is None else stdin.encode("utf-8"),
            timeout=timeout,
        )
        return subprocess.CompletedProcess(
            ran.args, ran.returncode, _text(ran.stdout), _text(ran.stderr)
        )

    def unavailable(self) -> str | None:
        """Why this tracker can't run here, or None. Reads no network: whether `gh` is installed
        and a remote points at GitHub, by its URL or by the SSH alias in it."""
        if not shutil.which("gh"):
            return "gh isn't installed"
        remotes = self._remotes()
        if any("github.com" in part for remote in remotes for part in remote):
            return None
        if any(self._alias_path(url) for _, url, _ in remotes):
            return None
        return "no remote on github.com"

    def _remotes(self) -> list[tuple[str, str, str]]:
        """Each line of `git remote -v`: the remote's name, its URL as git rewrites it
        (`insteadOf`), and `fetch` or `push`."""
        out = subprocess.run(
            ["git", "-C", str(self.home), "remote", "-v"], capture_output=True, encoding="utf-8"
        )
        lines = out.stdout.splitlines() if out.returncode == 0 else []
        found = (re.fullmatch(r"([^\t]*)\t(.*) \((fetch|push)\)(?: \[.*\])?", x) for x in lines)
        return [(m[1], m[2], m[3]) for m in found if m]

    def _alias_path(self, url: str) -> str | None:
        """The path of `url` where its host is an SSH alias of github.com's, or of
        `ssh.github.com`, GitHub's port-443 host, else None."""
        m = SSH_URL_RE.fullmatch(url)
        if not m or self._ssh_host(m["host"] or m["alias"]) not in GITHUB_SSH_HOSTS:
            return None
        return m["path"]

    def _ssh_host(self, host: str) -> str:
        """The host ssh would connect to for `host`, by the `HostName` in the person's ssh
        configuration, or `host` itself where ssh can't say. `ssh -G` reads the configuration and
        connects to nothing; each host is asked once."""
        if host not in self._ssh_hosts:
            self._ssh_hosts[host] = host.lower()
            if ssh := shutil.which("ssh"):
                try:
                    out = subprocess.run(
                        [ssh, "-G", host], capture_output=True, encoding="utf-8",
                        errors="replace", stdin=subprocess.DEVNULL, timeout=SSH_TIMEOUT,
                    )  # fmt: skip
                except (OSError, subprocess.TimeoutExpired):
                    return self._ssh_hosts[host]
                said = re.search(r"^hostname (\S+)$", out.stdout, re.M)
                if out.returncode == 0 and said:
                    self._ssh_hosts[host] = said[1].lower()
        return self._ssh_hosts[host]

    def ci(self, branch: str, sha: str, timeout: float) -> dict:
        """CI on commit `sha` of `branch`: `{"state", "runs", "why"}`, each run `{name, status,
        conclusion, url}`, by one `gh run list` given `timeout` seconds. Reads the network. A gh
        that fails, hangs or prints no list is `unknown`, never red."""

        def unknown(why: str) -> dict:
            return {"state": "unknown", "runs": [], "why": why}

        try:
            out = self._gh(
                "run", "list", "--commit", sha, "--branch", branch,
                "--json", CI_FIELDS, "--limit", str(CI_LIMIT), timeout=timeout,
            )  # fmt: skip
        except subprocess.TimeoutExpired:
            return unknown(f"gh run list timed out after {timeout:g}s")
        except OSError as e:
            return unknown(f"gh run list failed: {e}")
        if out.returncode:
            said = (out.stderr.strip().splitlines() or [""])[-1]
            return unknown(f"gh run list exited {out.returncode}" + (f": {said}" if said else ""))
        try:
            rows = json.loads(out.stdout)
        except ValueError:
            rows = None
        if not isinstance(rows, list):
            return unknown("gh run list --json printed no list")
        runs = [
            {k: r.get(f) for k, f in (("name", "workflowName"), ("status", "status"),
                                      ("conclusion", "conclusion"), ("url", "url"))}
            for r in rows
            if isinstance(r, dict) and r.get("headSha") == sha
        ]  # fmt: skip
        state, why = ci_state(runs)
        return {"state": state, "runs": runs, "why": why}

    def _read(self, *args: str, timeout: float | None = None) -> tuple[object, str]:
        """What a `gh` call that prints JSON answered, or None with why: it failed, ran past
        `timeout` seconds, wouldn't start or printed something else. Reads the network."""
        name = " ".join(["gh", *args[:2]])
        try:
            out = self._gh(*args, timeout=timeout)
        except subprocess.TimeoutExpired:
            return None, f"{name} timed out after {timeout:.0f}s"
        except OSError as e:
            return None, f"{name} failed: {e}"
        try:
            return (json.loads(out.stdout) if out.returncode == 0 else None), out.stderr.strip()
        except ValueError:
            return None, f"{name} printed no JSON"

    def proposal(self, ref: int | str | None, timeout: float | None = None) -> dict:
        """The pull request `ref` (its number, or its branch) as GitHub has it now: `{number, url,
        state, head, sha, approvals, approved, changes_requested, checks, check_runs, check_links,
        mergeable, behind, auto_merge, why}`, `check_runs` each check's word by its name
        (`check_runs()`) and `check_links` each failing check's own address (`check_links()`).
        `state` is `open`, `merged`, `closed` or, whenever it can't be read or `timeout` seconds
        run out, `unknown` with `why`; `head` is the branch's tip and `sha` the commit it merged
        as; `approved` and `changes_requested` are GitHub's verdict on the reviews, `behind`
        whether the branch must be updated before it can merge, and `auto_merge` is on only by
        rebase. With `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge,
        delete_branch, repo, signed_in, why}`, each None when it can't be read; `delete_branch` is
        whether GitHub deletes a merged branch itself, and `repo` the `owner/name` of the repo
        those settings are of, read in the same query (794 R1)."""
        if ref is None:
            return self._allows()
        pr, why = self._read("pr", "view", str(ref), "--json", PR_FIELDS, timeout=timeout)
        state = str(pr.get("state") or "").lower() if isinstance(pr, dict) else ""
        if state not in ("open", "merged", "closed"):
            blank = dict.fromkeys(proposal_of({"number": None, "url": None, "state": None}))
            why = why or f"gh pr view gave no state for {ref}"
            return {**blank, "state": "unknown", "why": why}
        return proposal_of(pr)

    def open_proposals(self, base: str, limit: int, timeout: float) -> dict:
        """The open pull requests into `base`, a fork's among them, from one listing of the newest
        `limit` within `timeout` seconds: `{open, more, why}`, each of `open` in `proposal()`'s
        shape with `listed_of()`'s keys, `more` whether the limit cut the listing. One that can't
        be read is none, with `why`. A person's from a fork also says whether it is `mine`, by
        `_login()`, read once and only then, within the time left; left out when unknown (797).
        Reads the network."""
        began = time.monotonic()
        rows, why = self._read(
            "pr", "list", "--base", base, "--state", "open", "--limit", str(limit + 1),
            "--json", PR_LISTED, timeout=timeout,
        )  # fmt: skip
        if not isinstance(rows, list):
            return {"open": [], "more": False, "why": why or "gh pr list printed no list"}
        listed = [listed_of(p) for p in rows[:limit]]
        people = [p for p in listed if p["fork"] and not p["bot"] and p["author"]]
        if people:
            login = self._login(people[0].get("url"), timeout - (time.monotonic() - began))
            if login:
                for p in people:
                    p["mine"] = p["author"].lower() == login.lower()
        return {"open": listed, "more": len(rows) > limit, "why": None}

    def _login(self, url: object, timeout: float) -> str | None:
        """The login `gh` keeps on this machine for the host of the pull request at `url`, or None
        when it can't be told for certain (797): a token in the environment `gh` would use for that
        host, which may be another account's, no login kept, or a read that fails or runs past
        `timeout` seconds. Reads `gh`'s own config, never the network."""
        host = urlsplit(url).hostname if isinstance(url, str) else None
        if not host or timeout <= 0:
            return None
        hosted = host in ("github.com", "localhost") or host.endswith(".ghe.com")
        if any(os.environ.get(name) for name in (HOST_TOKENS if hosted else SERVER_TOKENS)):
            return None
        try:
            out = self._gh("config", "get", "user", "--host", host, timeout=timeout)
        except (subprocess.TimeoutExpired, OSError):
            return None
        login = out.stdout.strip() if out.returncode == 0 else ""
        return login or None

    def _allows(self) -> dict:
        # `gh` fills `{owner}` and `{repo}` in from the checkout's own remote.
        seen = self._gh(
            "api", "graphql", "-F", "owner={owner}", "-F", "name={repo}",
            "-f", f"query={ALLOWS_QUERY}",
        )  # fmt: skip
        try:
            repo = json.loads(seen.stdout)["data"]["repository"]
            allows = {key: repo[name] for key, name in ALLOWS.items()}
            named = repo.get("nameWithOwner")
            named = named if isinstance(named, str) and named else None
            return {**allows, "repo": named, "signed_in": True, "why": None}
        except (ValueError, KeyError, TypeError):
            why = seen.stderr.strip() or "GitHub didn't say what the repo allows"
            # `gh` asks for a sign-in by exit 4, or in its answer to a token GitHub refused.
            out = seen.returncode == 4 or "gh auth login" in why
            return {**dict.fromkeys(ALLOWS), "repo": None, "signed_in": False if out else None,
                    "why": why}  # fmt: skip

    def land_facts(self, base: str, since: str, timeout: float, enough: int = 2) -> dict:
        """What setup's landing question shows as its evidence (603): `{requires_pr, protected,
        organisation, authors, capped, why}`. `requires_pr` is whether a pull request is the only
        way onto `base`, by a ruleset's `pull_request` rule or classic protection's reviews;
        `authors` the distinct authors of `base`'s commits since `since`, by login, else email,
        bots left out, read a page of `LAND_PAGE` at a time until the window ends, `enough` are
        seen or `LAND_PAGES` are read, `capped` when it stopped at that cap short of `enough`, its
        count then only a lower bound (621). A `base` GitHub
        doesn't have yet, or an empty repo, has none and needs no pull request. Each fact that
        can't be read within `timeout` seconds a call is None, never guessed, with why under its
        name in `why`. Reads alone: `gh repo view` and `gh api` GETs."""
        repo, branch = "repos/{owner}/{repo}", quote(base, safe="")
        facts: dict = {"requires_pr": None, "protected": None, "organisation": None,
                       "authors": None, "capped": False}  # fmt: skip
        why: dict[str, str] = {}
        seen, said = self._read("api", f"{repo}/branches/{branch}", timeout=timeout)
        if seen is None and "Branch not found" in said:
            facts.update(requires_pr=False, protected=False, authors=0)
        else:
            if isinstance(seen, dict) and isinstance(seen.get("protected"), bool):
                facts["protected"] = seen["protected"]
            else:
                why["protected"] = said or f"GitHub said nothing of {base}'s protection"
            facts["requires_pr"], unread = self._requires_pr(repo, branch, facts["protected"],
                                                             timeout)  # fmt: skip
            if unread:
                why["requires_pr"] = unread
            facts["authors"], facts["capped"], unread = self._authors(repo, base, since, timeout,
                                                                      enough)  # fmt: skip
            if unread:
                why["authors"] = unread
        seen, said = self._read("repo", "view", "--json", "isInOrganization", timeout=timeout)
        owned = seen.get("isInOrganization") if isinstance(seen, dict) else None
        if isinstance(owned, bool):
            facts["organisation"] = owned
        else:
            why["organisation"] = said or "GitHub said nothing of the repo's owner"
        return {**facts, "why": why}

    def permission(self, timeout: float) -> dict:
        """The signed-in account's role on the repo, `{role, why}` (682): `role` one of `ROLES`,
        lower-cased, from one `gh repo view --json viewerPermission` given `timeout` seconds; None,
        with why, for any other value, a timeout, a `gh` that fails or is signed out, or no JSON.
        Close offers a direct landing by it; GitHub's reply to the push is still the authority.
        Reads alone."""
        seen, said = self._read("repo", "view", "--json", "viewerPermission", timeout=timeout)
        role = seen.get("viewerPermission") if isinstance(seen, dict) else None
        if role in ROLES:
            return {"role": role.lower(), "why": None}
        if seen is not None:
            said = f"GitHub gave {role!r} as the account's role, not one of {', '.join(ROLES)}"
        return {"role": None, "why": said or "GitHub said nothing of the account's role"}

    def allow_auto_merge(self, repo: str, timeout: float) -> dict:
        """Turn on "Allow auto-merge" in `repo`, `owner/name` (782 R8, 794 R6): `{why}`, None
        when GitHub took it, else its words, from one `gh api -X PATCH` given `timeout` seconds,
        to that repo alone, never the one `gh` would resolve. The one call here that changes a
        repo's settings, made only by `sdlc.py allow-auto-merge`."""
        try:
            out = self._gh(
                "api", "-X", "PATCH", f"repos/{repo}", "-F", "allow_auto_merge=true",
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
        self, repo: str, branch: str, protected: bool | None, timeout: float
    ) -> tuple[bool | None, str | None]:
        """Whether a pull request is the only way onto the branch, in three values: a ruleset's
        rule, which anyone who reads the repo may see, or else classic protection's reviews, which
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
            reviewed = f"{path}/required_pull_request_reviews"
            found, said = self._read("api", reviewed, timeout=timeout)
            if isinstance(found, dict):
                reviews = max(reviews, _count(found.get("required_approving_review_count")))
            elif "not enabled" not in said:
                why = why or said or "GitHub said nothing of the branch's required reviews"
        elif protected is None:
            why = why or said or "the branch's protection couldn't be read"
        return {"checks": sorted(checks), "reviews": reviews, "whole": why is None, "why": why}

    def _authors(
        self, repo: str, base: str, since: str, timeout: float, enough: int
    ) -> tuple[int | None, bool, str | None]:
        """(people, capped, why): the distinct authors of `base`'s commits since `since`, by
        login, else email, a login ending `[bot]` left out; 0 in an empty repo. Pages are read
        until one comes back short (the window has ended), `enough` people are seen, or
        `LAND_PAGES` are read; `capped` only for the last, on a full page short of `enough`."""
        query = f"sha={quote(base, safe='')}&since={quote(since, safe='')}&per_page={LAND_PAGE}"
        people: set[str] = set()
        for page in range(1, LAND_PAGES + 1):
            rows, said = self._read("api", f"{repo}/commits?{query}&page={page}", timeout=timeout)
            if rows is None and "Git Repository is empty" in said:
                return 0, False, None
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

    def closing(self, numbers: list[int]) -> str:
        """The lines that have GitHub close each of these issues as the pull request whose text
        holds them merges."""
        return "\n".join(f"Closes #{n}" for n in numbers)

    @staticmethod
    def defused(text: str) -> str:
        """`text` with every reference a closing keyword stands right before put in backticks, so a
        pull request that quotes somebody's prose closes nothing by it: "fixes #12" becomes
        "fixes `#12`". The same everywhere, a code span and a fence included, since telling a real
        one from a stray backtick takes a markdown parser: a backtick always comes between the two.
        A second pass changes nothing: this makes passes until one does, since a link can hold a
        reference in its text and another as its URL. Pure, so it is tested on every platform."""
        while True:
            out = CLOSING_PAIR_RE.sub(lambda m: f"{m[1]}`{m[2]}`" if m[1] else m[0], text)
            if out == text:
                return out
            text = out

    def propose(self, change: dict) -> dict:
        """Open a pull request from the pushed `change["branch"]` into `change["base"]`, or bring
        the one already open from it up to date, then turn on auto-merge by rebase for the
        pushed commit `change["sha"]`: `{number, url, auto_merge, why, error}`. `why` is
        GitHub's reason when auto-merge stays off, which is never a failure; `error` why there is no
        pull request. A None `title` leaves an open one's text as it is. With `withdraw`, a reason,
        it closes the open one with that comment instead, and having none is fine, `number` None
        then. It never merges, approves or reviews."""
        out = {"number": None, "url": None, "auto_merge": False, "why": None, "error": None}
        branch, base = change["branch"], change["base"]
        listed = self._gh(
            "pr", "list", "--head", branch, "--state", "open", "--json",
            "number,url,id,isCrossRepository,baseRefName,autoMergeRequest",
        )  # fmt: skip
        try:
            found = json.loads(listed.stdout) if listed.returncode == 0 else None
        except json.JSONDecodeError:
            found = None
        if found is None:
            return {**out, "error": f"gh pr list failed: {listed.stderr.strip()}"}
        # A fork can hold a branch of the same name: only this repo's own is the change's.
        pr = next((p for p in found if not p.get("isCrossRepository")), None)
        if change.get("withdraw"):
            if pr is None:
                return out
            made = self._gh("pr", "close", str(pr["number"]), "--comment", change["withdraw"])
            err = f"gh pr close failed: {made.stderr.strip()}" if made.returncode else None
            return {**out, "number": pr["number"], "url": pr["url"], "error": err}
        text = ["--title", change["title"] or "", "--body-file", "-"]
        if pr is None:
            made = self._gh("pr", "create", "--head", branch, "--base", base, *text,
                            stdin=change["body"])  # fmt: skip
            if made.returncode != 0:
                return {**out, "error": f"gh pr create failed: {made.stderr.strip()}"}
            out["url"] = _url(made)
            seen = self._gh("pr", "view", out["url"].rsplit("/", 1)[-1], "--json",
                            "number,url,id,autoMergeRequest")  # fmt: skip
            try:
                pr = json.loads(seen.stdout) if seen.returncode == 0 else {}
            except json.JSONDecodeError:
                pr = {}
            number = out["url"].rsplit("/", 1)[-1]
            pr = {"number": int(number) if number.isdigit() else None, "url": out["url"], **pr}
        elif change["title"] is not None or pr.get("baseRefName") != base:
            moved = ["--base", base] if pr.get("baseRefName") != base else []
            said = text if change["title"] is not None else []
            made = self._gh("pr", "edit", str(pr["number"]), *moved, *said, stdin=change["body"])
            if made.returncode != 0:
                return {**out, "number": pr["number"], "url": pr["url"],
                        "error": f"gh pr edit failed: {made.stderr.strip()}"}  # fmt: skip
        on, why = self._auto_merge(pr, change["sha"])
        return {**out, "number": pr["number"], "url": pr["url"], "auto_merge": on, "why": why}

    def _auto_merge(self, pr: dict, head: str) -> tuple[bool, str | None]:
        """Turn on auto-merge by rebase for `pr` while its head is the commit `head`, unless it is
        on already: (on, why not)."""
        if (pr.get("autoMergeRequest") or {}).get("mergeMethod") == "REBASE":
            return True, None
        if not pr.get("id"):
            return False, "GitHub gave no id for the pull request"
        made = self._gh("api", "graphql", "-f", f"id={pr['id']}", "-f", f"head={head}",
                        "-f", f"query={AUTO_MERGE}")  # fmt: skip
        if made.returncode == 0:
            return True, None
        return False, made.stderr.strip() or "GitHub refused auto-merge"

    # ------------------------------------------------------------ reviewing a pull request
    #
    # A teammate's, read for `sdlc.py review-pr` and reviewed on the person's yes (537).

    PULL_LINK_RE = re.compile(
        r"https?://github\.com/([\w.-]+/[\w.-]+)/pull/([1-9]\d*)(?:[/?#].*)?", re.I
    )

    def pull(self, ref: str, into: tuple[str, str] | None = None) -> dict:
        """The pull request `ref` (its number or its link) as GitHub has it now: `{repo, number,
        url, author, title, body, state, base, head, draft, auto_merge}`, `head` its tip's commit,
        or `{why}` when it can't be read or no remote here is its repo's. With `into`, two ref
        names, it also fetches the head into the first and the base branch into the second, and
        moves no other ref."""
        ref = ref.strip()
        link = self.PULL_LINK_RE.fullmatch(ref)
        if not link and not re.fullmatch(r"#?[1-9]\d*", ref):
            return {"why": f"{ref!r} is neither a pull request's number nor a link to one"}
        if link and not self._remote_of(link[1]):
            return {"why": f"no remote of this checkout points at {link[1]}"}
        named = f"https://github.com/{link[1]}/pull/{link[2]}" if link else ref.lstrip("#")
        seen = self._gh("pr", "view", named, "--json", PULL_FIELDS)
        try:
            pr = json.loads(seen.stdout) if seen.returncode == 0 else {}
            url, number, base = pr["url"], pr["number"], pr["baseRefName"]
            repo = self.PULL_LINK_RE.fullmatch(url)[1]
            out = {
                "repo": repo, "number": number, "url": url, "title": pr.get("title") or "",
                # GitHub shows a deleted account as `ghost`.
                "author": (pr.get("author") or {}).get("login") or "ghost",
                "body": pr.get("body") or "", "state": pr["state"].lower(), "base": base,
                "head": pr["headRefOid"], "draft": bool(pr.get("isDraft")),
                "auto_merge": bool(pr.get("autoMergeRequest")),
            }  # fmt: skip
        except (ValueError, KeyError, TypeError, AttributeError):
            said = seen.stderr.strip() or "gh pr view gave no pull request"
            return {"why": f"couldn't read pull request {ref}: {said}"}
        remote = self._remote_of(repo)
        if not remote:
            return {"why": f"no remote of this checkout points at {repo}"}
        if into:
            specs = (f"+refs/pull/{number}/head:{into[0]}", f"+refs/heads/{base}:{into[1]}")
            if why := self._fetch(remote, *specs):
                return {"why": f"couldn't fetch pull request #{number} from {remote}: {why}"}
        return out

    def _remote_of(self, repo: str) -> str | None:
        """The remote of this checkout that fetches from `repo` (`owner/name`) on GitHub: one whose
        URL says github.com, else one whose host is an SSH alias of it."""
        fetched = [(name, url) for name, url, way in self._remotes() if way == "fetch"]
        for read in (self._named_repo, self._alias_repo):
            for name, url in fetched:
                if (read(url) or "").lower() == repo.lower():
                    return name
        return None

    def _named_repo(self, url: str) -> str | None:
        """The `owner/name` of a remote whose URL says github.com, else None."""
        m = GITHUB_URL_RE.search(url)
        return m["repo"] if m else None

    def _alias_repo(self, url: str) -> str | None:
        """The `owner/name` of a remote whose host is an SSH alias of GitHub's, else None."""
        m = re.fullmatch(REPO_PATH, self._alias_path(url) or "")
        return m["repo"] if m else None

    def issues_url(self, url: str) -> str | None:
        """What the number of an issue of the repo a remote's `url` names goes after to link it, or
        None where that isn't a repo on GitHub, by its URL or by the SSH alias in it. Reads no
        network."""
        repo = self._named_repo(url) or self._alias_repo(url)
        return f"https://github.com/{repo}/issues/" if repo else None

    def _fetch(self, remote: str, *specs: str) -> str | None:
        """Fetch `specs` alone: None, or what git said. No tracking ref, tag, `FETCH_HEAD` or
        remote `HEAD` moves, nothing is pruned, and no hook runs, whatever the person's config
        says; and git never asks for a password."""
        # git 2.50 leaves the remote's `HEAD` alone on a fetch that names its refspecs, with
        # `followRemoteHEAD` or without: it is said for a git that doesn't.
        try:
            out = subprocess.run(
                ["git", "-C", str(self.home), "-c", f"core.hooksPath={os.devnull}",
                 "-c", f"remote.{remote}.followRemoteHEAD=never", "fetch", "--quiet", "--refmap=",
                 "--no-tags", "--no-write-fetch-head", "--no-prune", "--no-recurse-submodules",
                 "--no-auto-maintenance", remote, *specs],
                capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
                env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
            )  # fmt: skip
        except OSError as e:
            return str(e)
        return (out.stderr.strip() or f"git exited {out.returncode}") if out.returncode else None

    def review(self, repo: str, number: int, payload: dict) -> tuple[str | None, str | None]:
        """Post one review of pull request `number` of `repo` under `gh`'s login, `payload` as
        GitHub's API takes it: (its URL, None), or (None, why). The one call that reviews."""
        made = self._gh(
            "api", f"repos/{repo}/pulls/{number}/reviews", "--method", "POST", "--input", "-",
            stdin=json.dumps(payload),
        )  # fmt: skip
        if made.returncode != 0:
            return None, made.stderr.strip() or made.stdout.strip() or "gh couldn't post the review"
        try:
            return json.loads(made.stdout).get("html_url") or "", None
        except (ValueError, AttributeError):
            return "", None  # posted: only its URL is missing

    def reviewed(self, repo: str, number: int, marker: str) -> tuple[str | None, str | None]:
        """(the URL of the login's own review of the pull request whose body holds `marker`, None),
        (None, None) with none, or (None, why) when they can't be listed."""
        login = self.login()
        if not login:
            return None, "couldn't read the gh login"
        out = self._gh(
            "api", "--paginate", f"repos/{repo}/pulls/{number}/reviews?per_page=100",
            "--jq", ".[] | {user: .user.login, body, url: .html_url}",
        )  # fmt: skip
        if out.returncode != 0:
            return None, out.stderr.strip() or "gh couldn't list the reviews"
        try:
            rows = [json.loads(line) for line in out.stdout.splitlines() if line.strip()]
        except ValueError:
            return None, "gh's list of reviews didn't parse"
        for r in rows:
            if marker in (r.get("body") or "") and r.get("user") == login:
                return r.get("url") or "", None
        return None, None

    def readiness(self) -> list[tuple[str, str, str]]:
        authed = self._gh("auth", "token").returncode == 0
        return [
            (
                "gh auth",
                "ok" if authed else "missing",
                "signed in" if authed else "run `gh auth login`",
            )
        ]

    def _labels(self, names: set[str]) -> None:
        """Make sure each label exists; one that already does is left alone. A failure here shows
        up as the edit that needed it."""
        for name in sorted(names):
            group = name.split(":", 1)[0]
            args = ["label", "create", name, "--color", COLOURS.get(group, "EDEDED")]
            what = DESCRIPTION if name == ARCHIVE_LABEL else f"sdlc {group}"
            args += ["--description", what]
            self._gh(*args)

    def _view(
        self, ref: str, fields: str = "number,url,state,title,body,comments,labels"
    ) -> dict | None:
        seen = self._gh("issue", "view", ref, "--json", fields)
        try:
            return json.loads(seen.stdout) if seen.returncode == 0 else None
        except json.JSONDecodeError:
            return None

    @staticmethod
    def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
        return name in {lb.get("name") for lb in issue.get("labels") or []}

    def _default_branch(self) -> tuple[str | None, str | None]:
        """(the repo's GitHub default branch, None), or (None, why)."""
        seen = self._gh("repo", "view", "--json", "defaultBranchRef")
        try:
            name = json.loads(seen.stdout)["defaultBranchRef"]["name"]
        except (ValueError, KeyError, TypeError):
            name = None
        if seen.returncode != 0 or not name:
            return None, seen.stderr.strip() or "gh repo view gave no default branch"
        return name, None

    def _change_issue(self, change: dict) -> dict | None:
        """The issue /sdlc:intent opened for this change: the issue of its number, labelled, and
        marked for this slug when it was opened. An unrelated issue that happens to share its
        number is never touched."""
        issue = self._view(str(int(change["id"])))
        if not issue or not self._labelled(issue):
            return None
        body = issue.get("body") or ""
        marks = (f"<!-- sdlc:{change['slug']} -->", f"<!-- sdlc:{change['name']} -->")
        return issue if any(m in body for m in marks) else None

    def _dependency(self, n: int) -> str | None:
        """Issue `n` when it is labelled and marked as a change's, else None."""
        issue = self._view(str(n))
        ok = issue and self._labelled(issue) and "<!-- sdlc:" in (issue.get("body") or "")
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
                "api", "repos/{owner}/{repo}/milestones?state=open&per_page=100",
                "--jq", "[.[].title]",
            )  # fmt: skip
        elif field == "assignees":
            out = self._gh(
                "api", "repos/{owner}/{repo}/assignees?per_page=100", "--jq", "[.[].login]"
            )
        elif field == "project":
            owner = self._gh("repo", "view", "--json", "owner", "--jq", ".owner.login")
            if owner.returncode != 0:
                return None, f"gh repo view failed: {owner.stderr.strip()}"
            out = self._gh(
                "project", "list", "--owner", owner.stdout.strip(), "--format", "json",
                "--jq", "[.projects[].title]",
            )  # fmt: skip
        else:
            return None, f"GitHub has no issue field {field!r}"
        if out.returncode != 0:
            return None, out.stderr.strip() or f"gh failed listing {field}"
        try:
            return json.loads(out.stdout or "[]"), None
        except json.JSONDecodeError:
            return None, f"gh's {field} list didn't parse"

    def _create(self, title: str, labels: set[str], body: str) -> subprocess.CompletedProcess:
        """A new issue with these labels, assigned to whoever runs this."""
        self._labels(labels)
        args = ["issue", "create", "--title", title, "--body-file", "-", "--assignee", "@me"]
        for name in sorted(labels):
            args += ["--label", name]
        return self._gh(*args, stdin=body)

    def claim(
        self, slug: str, title: str, tier: int, used: set[int]
    ) -> tuple[int | None, str | None, str | None]:
        """Open the change's issue: (its number, URL, None), or (None, URL or None, why). The
        change is named after the number. No lock: GitHub hands out each number once, to whoever
        asks."""
        body = (
            f"<!-- sdlc:{slug} -->\nOpened by `/sdlc:intent`, which fills it in once the intent "
            "is written. Updated at each stage; archived by `/sdlc:close`.\n"
        )
        made = self._create(title, {ARCHIVE_LABEL, f"tier: {tier}", "stage: plan"}, body)
        url = _url(made)
        try:
            n = int(url.rstrip("/").rsplit("/", 1)[1])
        except (IndexError, ValueError):
            why = made.stderr.strip() or made.stdout.strip()
            return None, None, f"gh issue create failed: {why}"
        if n in used:
            left = self.drop(url, f"#{n} is already a change number here")
            what = f"it is still open: close it by hand ({left})" if left else "closed it"
            return (
                None,
                url,
                (
                    f"issue #{n} has a number a locally numbered open change already holds, so "
                    f'{what}. Keep `[archive] target` off "github" until those changes are closed'
                ),
            )
        return n, url, None

    def drop(self, url: str, why: str) -> str | None:
        """Close an issue `claim()` opened for a change that was never made, as not planned: None,
        or why it is still open. Its `stage:` label goes too, in an edit of its own whose refusal
        is skipped, so a closed issue doesn't still read `stage: plan`."""
        closed = self._gh(
            "issue", "close", url, "--reason", "not planned", "--comment", f"Not opened: {why}."
        )
        if closed.returncode != 0:
            return closed.stderr.strip() or f"gh issue close exited {closed.returncode}"
        seen = (self._view(url, "labels") or {}).get("labels") or []
        stages = sorted(n for n in {lb.get("name") or "" for lb in seen} if n.startswith("stage: "))
        if stages:
            self._gh("issue", "edit", url, *(a for n in stages for a in ("--remove-label", n)))
        return None

    # ------------------------------------------------------------ intake
    #
    # Issues filed by people who don't run a session. The core decides what each one is and
    # renders every comment; these only read GitHub and set what they are told.

    INTAKE_FIELDS = "number,url,title,body,labels,author,createdAt,comments"

    def _issues(self, *args: str, fields: str, limit: int) -> tuple[list[dict] | None, str | None]:
        out = self._gh(
            "issue", "list", "--state", "open", *args, "--json", fields, "--limit", str(limit)
        )
        if out.returncode != 0:
            return None, out.stderr.strip() or "gh issue list failed"
        try:
            return json.loads(out.stdout or "[]"), None
        except json.JSONDecodeError:
            return None, "gh issue list didn't parse"

    @staticmethod
    def _names(issue: dict) -> set[str]:
        return {lb.get("name") or "" for lb in issue.get("labels") or []}

    @staticmethod
    def _replied(issue: dict) -> bool:
        """Whether the issue's author has commented since the newest comment asking for detail.
        With no such comment, the label was set by hand, and the issue is read as answered."""
        author = (issue.get("author") or {}).get("login")
        comments = issue.get("comments") or []
        asked = [k for k, c in enumerate(comments) if NEEDS_INFO_MARKER in (c.get("body") or "")]
        if not asked:
            return True
        later = comments[asked[-1] + 1 :]
        return any((c.get("author") or {}).get("login") == author for c in later)

    def intake(self, limit: int = 200) -> tuple[list[dict] | None, bool, str | None]:
        """The open issues no change claims and triage hasn't recorded: (issues, whether more than
        `limit` were left out, None), or (None, False, why). One waiting on its author for detail
        comes back once the author has replied, flagged `replied`."""
        items, err = self._issues(fields=self.INTAKE_FIELDS, limit=limit + 1)
        if items is None:
            return None, False, err
        more = len(items) > limit
        out = []
        for i in items[:limit]:
            names = self._names(i)
            # A seed's holder is the register's, never intake (558).
            if names & {ARCHIVE_LABEL, LANDED, TRIAGED, *SEED_LABELS}:
                continue
            waiting = NEEDS_INFO in names
            if waiting and not self._replied(i):
                continue
            out.append(
                {
                    "number": i.get("number"),
                    "url": i.get("url"),
                    "title": i.get("title"),
                    "body": i.get("body") or "",
                    "labels": sorted(names),
                    "author": (i.get("author") or {}).get("login"),
                    "created": i.get("createdAt"),
                    "replied": waiting,
                }
            )
        return out, more, None

    # ------------------------------------------------------------ the register on issues
    #
    # The register as GitHub issues (558): each a holder carrying a seed label, its entries
    # comments. Core renders every title, body and comment, keeps the record of what was sent and
    # reads the entries out; these list holders as dicts and set what they are told.

    HOLDER_FIELDS = "number,url,state,title,body,labels,comments"
    ISSUE_COMMENT_RE = re.compile(r"#issuecomment-(\d+)$")

    @classmethod
    def _holder(cls, issue: dict) -> dict:
        """An issue as core reads a holder: its labels as names, each comment's database `id`
        (from its URL), author, `association` and creation time."""
        comments = []
        for c in issue.get("comments") or []:
            m = cls.ISSUE_COMMENT_RE.search(c.get("url") or "")
            comments.append({
                "id": int(m.group(1)) if m else None, "url": c.get("url"),
                "author": (c.get("author") or {}).get("login"),
                "association": c.get("authorAssociation") or "NONE",
                "body": c.get("body") or "", "created": c.get("createdAt") or "",
            })  # fmt: skip
        return {
            "number": issue.get("number"), "url": issue.get("url"),
            "state": issue.get("state"), "title": issue.get("title") or "",
            "body": issue.get("body") or "", "labels": sorted(cls._names(issue)),
            "comments": comments,
        }  # fmt: skip

    def holders(
        self, labels: tuple[str, ...], every: bool = False, limit: int = 500
    ) -> tuple[list[dict] | None, str | None]:
        """The issues carrying any of `labels`, open ones, or with `every` of any state, each as
        `_holder()` gives it, by number: (holders, None), or (None, why)."""
        found: dict[int, dict] = {}
        for name in labels:
            out = self._gh(
                "issue", "list", "--state", "all" if every else "open", "--label", name,
                "--json", self.HOLDER_FIELDS, "--limit", str(limit),
            )  # fmt: skip
            if out.returncode != 0:
                return None, out.stderr.strip() or "gh issue list failed"
            try:
                items = json.loads(out.stdout or "[]")
            except json.JSONDecodeError:
                return None, "gh issue list didn't parse"
            for i in items:
                if isinstance(i, dict) and i.get("number") is not None:
                    found[i["number"]] = self._holder(i)
        return [found[n] for n in sorted(found)], None

    def issue(self, number: int) -> tuple[dict | None, str | None]:
        """Issue `number` as GitHub has it now, in any state, as `_holder()` gives one: (issue,
        None), or (None, why). Read-only. The register reads it four ways: an issue someone filed,
        before it holds an entry there (`filed()`, 585); whether a write recorded as made landed,
        where the listing doesn't show it (`_shown()`, 737); whether a post recorded as sent
        landed (`_post_once()`, 737); and each issue a write touched lately, in a lagging
        listing's place (`fresh()`, 783)."""
        seen = self._view(str(int(number)), self.HOLDER_FIELDS)
        if seen is None:
            return None, f"gh issue view failed on #{int(number)}"
        return self._holder(seen), None

    def verdict_comments(self, limit: int = 500) -> tuple[list[dict] | None, str | None]:
        """Where triage's verdicts are, as `_holder()` gives each issue: every open one, and every
        one labelled `triaged`, closed or not; (issues, None), or (None, why)."""
        found, why = self.holders((TRIAGED,), every=True, limit=limit)
        if found is None:
            return None, why
        items, why = self._issues(fields=self.HOLDER_FIELDS, limit=limit)
        if items is None:
            return None, why
        held = {h["number"]: h for h in found}
        for i in items:
            held.setdefault(i.get("number"), self._holder(i))
        return [held[n] for n in sorted(n for n in held if n is not None)], None

    ISSUE_URL_RE = re.compile(r"/issues/(\d+)$")
    DROPPED_FIELDS = "number,title,body,labels,stateReason,createdAt,closedAt,comments"

    def dropped_issues(self, limit: int = 1000) -> tuple[list[dict] | None, str | None]:
        """The closed issues labelled `sdlc` and `stage: dropped`, a change's dropped without a
        commit among them (590 R14), as `gh` gives them: their `number`, `title`, `body`, `labels`,
        `stateReason`, `createdAt`, `closedAt` and `comments`, each comment its `association` and
        `body` alone, no login; (issues, None), or (None, why). Core decides which is a drop, and
        which comment it trusts."""
        try:
            out = self._gh(
                "issue", "list", "--state", "closed", "--label", ARCHIVE_LABEL,
                "--label", "stage: dropped", "--json", self.DROPPED_FIELDS,
                "--limit", str(limit),
            )  # fmt: skip
        except OSError as e:
            return None, f"gh issue list failed: {e}"
        if out.returncode != 0:
            return None, out.stderr.strip() or "gh issue list failed"
        try:
            items = json.loads(out.stdout or "[]")
        except json.JSONDecodeError:
            return None, "gh issue list didn't parse"
        return [
            {**i, "comments": [
                {"association": c.get("authorAssociation") or "NONE", "body": c.get("body") or ""}
                for c in i.get("comments") or [] if isinstance(c, dict)
            ]}
            for i in items if isinstance(i, dict)
        ], None  # fmt: skip

    def register_history(self, since: str | None) -> tuple[list[dict] | None, str | None]:
        """Every issue comment in the repo updated at `since` or after (an ISO time; every one
        with None), what the register's history is read from (590): its `issue` number, `id`,
        `author`, `association`, `body`, `created` and `updated`; (comments, None), or (None,
        why). One paginated read, its pages decoded one JSON array after another, whatever `gh`
        prints between them."""
        path = "repos/{owner}/{repo}/issues/comments?per_page=100"
        if since:
            path += f"&since={quote(since, safe=':-')}"
        try:
            out = self._gh("api", "--paginate", path)
        except OSError as e:
            return None, f"gh api failed: {e}"
        if out.returncode != 0:
            return None, out.stderr.strip() or "gh api failed reading the issues' comments"
        try:
            items = json_arrays(out.stdout)
        except ValueError:
            return None, "gh api printed something other than the comments' pages"
        found = []
        for c in items:
            m = self.ISSUE_URL_RE.search(c.get("issue_url") or "") if isinstance(c, dict) else None
            if m is None:
                continue
            found.append({
                "issue": int(m.group(1)), "id": c.get("id"),
                "author": (c.get("user") or {}).get("login"),
                "association": c.get("author_association") or "NONE",
                "body": c.get("body") or "", "created": c.get("created_at") or "",
                "updated": c.get("updated_at") or c.get("created_at") or "",
            })  # fmt: skip
        return found, None

    def open_holder(
        self, title: str, labels: set[str], body: str
    ) -> tuple[int | None, str, str | None]:
        """Open a holder with these labels, assigned to nobody: (its number, URL, None), or
        (None, URL or "", why)."""
        self._labels(labels)
        args = ["issue", "create", "--title", title, "--body-file", "-"]
        for name in sorted(labels):
            args += ["--label", name]
        made = self._gh(*args, stdin=body)
        url = _url(made)
        try:
            return int(url.rstrip("/").rsplit("/", 1)[1]), url, None
        except (IndexError, ValueError):
            why = made.stderr.strip() or made.stdout.strip() or f"gh exited {made.returncode}"
            return None, url, f"gh issue create failed: {why}"

    def post(self, number: int, body: str) -> tuple[int | None, str, str | None]:
        """Post a comment on issue `number`: (its id, when its URL says it, the URL, None), or
        (None, "", why)."""
        said = self._gh("issue", "comment", str(number), "--body-file", "-", stdin=body)
        if said.returncode != 0:
            return None, "", f"gh issue comment failed on #{number}: {said.stderr.strip()}"
        url = _url(said)
        m = self.ISSUE_COMMENT_RE.search(url)
        return (int(m.group(1)) if m else None), url, None

    def edit_comment(self, comment: int, body: str) -> str | None:
        """Replace comment `comment`'s text: None, or why not."""
        made = self._gh(
            "api", "--method", "PATCH", f"repos/{{owner}}/{{repo}}/issues/comments/{comment}",
            "--input", "-", stdin=json.dumps({"body": body}),
        )  # fmt: skip
        if made.returncode != 0:
            return f"gh api failed editing comment {comment}: {made.stderr.strip()}"
        return None

    def edit_holder(
        self,
        number: int,
        add: set[str] = frozenset(),
        remove: set[str] = frozenset(),
        body: str | None = None,
        title: str | None = None,
    ) -> str | None:
        """Add and remove labels on issue `number`, and replace its body and its title when each
        is given: None, or why not. Nothing to do calls nothing."""
        args = [a for n in sorted(add) for a in ("--add-label", n)]
        args += [a for n in sorted(remove) for a in ("--remove-label", n)]
        if title is not None:
            args += ["--title", title]
        if body is not None:
            args += ["--body-file", "-"]
        if not args:
            return None
        self._labels(set(add))
        made = self._gh("issue", "edit", str(number), *args, stdin=body)
        if made.returncode != 0:
            return f"gh issue edit failed on #{number}: {made.stderr.strip()}"
        return None

    def block(self, number: int, by: int) -> str | None:
        """Make issue `number` blocked by issue `by`, unless it is already: None, or why not."""
        seen = self._view(str(number), "blockedBy") or {}
        nodes = (seen.get("blockedBy") or {}).get("nodes") or []
        if any(b.get("number") == by for b in nodes):
            return None
        made = self._gh("issue", "edit", str(number), "--add-blocked-by", str(by))
        if made.returncode != 0:
            return f"gh issue edit #{number} --add-blocked-by {by} failed: {made.stderr.strip()}"
        return None

    def close_holder(self, number: int, reason: str) -> str | None:
        """Close issue `number` as `completed` or `not planned`: None, or why not."""
        made = self._gh("issue", "close", str(number), "--reason", reason)
        if made.returncode != 0:
            return f"gh issue close failed on #{number}: {made.stderr.strip()}"
        return None

    def dangling(
        self, recorded: set[int], limit: int = 200
    ) -> tuple[list[dict] | None, str | None]:
        """The open issues labelled `triaged` that `recorded`, the numbers the repo records, doesn't
        name: (issues, None), or (None, why). The core says what the repo records."""
        items, err = self._issues("--label", TRIAGED, fields="number,url,title", limit=limit)
        if items is None:
            return None, err
        return [i for i in items if i.get("number") not in recorded], None

    def open_numbers(self, limit: int = 1000) -> set[int] | None:
        """The numbers of the repo's open issues, or None when they can't be listed."""
        items, _ = self._issues(fields="number", limit=limit)
        return None if items is None else {i["number"] for i in items if "number" in i}

    def open_marks(self, limit: int = 1000) -> dict[int, dict] | None:
        """Each open issue's number, whether it is `triaged` and `needs_info`, and its comments'
        bodies, in one listing, or None when they can't be listed: what `mark()` would view one
        issue at a time, so core can pass over an issue already marked."""
        items, _ = self._issues(fields="number,labels,comments", limit=limit)
        if items is None:
            return None
        out = {}
        for i in items:
            if "number" in i:
                names = self._names(i)
                out[i["number"]] = {
                    "triaged": TRIAGED in names,
                    "needs_info": NEEDS_INFO in names,
                    "comments": [c.get("body") or "" for c in i.get("comments") or []],
                }
        return out

    # ------------------------------------------------------------ upstream
    #
    # A bug in the plugin, filed on the plugin's own repo (`sdlc.py upstream`), whatever
    # `archive.target` says. Core renders the title and body and keeps the record; these take
    # every value as an argument and set nothing GitHub drops for someone without push access to
    # the repo: no label, assignee or milestone.

    UPSTREAM_REPO_RE = re.compile(r"^https://github\.com/([\w.-]+)/([\w.-]+?)(?:\.git)?/?$")

    @classmethod
    def repo_of(cls, url: str | None) -> str | None:
        """`owner/name` from a manifest's `repository`, or None when it isn't a repo on GitHub."""
        m = cls.UPSTREAM_REPO_RE.match(url or "")
        return f"{m[1]}/{m[2]}" if m else None

    @staticmethod
    def new_issue_url(repo: str) -> str:
        return f"https://github.com/{repo}/issues/new"

    def upstream_unavailable(self) -> str | None:
        """Why no issue can be filed from here, or None: `gh` installed and logged in. Reads no
        network; unlike `unavailable()`, the host's own remotes have no bearing."""
        if not shutil.which("gh"):
            return "gh isn't installed"
        if self._gh("auth", "token").returncode != 0:
            return "run `gh auth login`"
        return None

    def login(self) -> str | None:
        """The login `gh` files as, or None when it can't be read."""
        out = self._gh("api", "user", "--jq", ".login")
        name = out.stdout.strip() if out.returncode == 0 else ""
        return name or None

    def find_issue(self, repo: str, marker: str) -> tuple[dict | None, str | None]:
        """(the login's own issue on `repo` whose body holds `marker`, None), (None, None) with
        none, or (None, why) when they can't be listed: whether a stopped send made one."""
        out = self._gh(
            "issue", "list", "--repo", repo, "--author", "@me", "--state", "all",
            "--json", "number,url,body", "--limit", "200",
        )  # fmt: skip
        if out.returncode != 0:
            return None, out.stderr.strip() or "gh issue list failed"
        try:
            items = json.loads(out.stdout or "[]")
        except json.JSONDecodeError:
            return None, "gh issue list didn't parse"
        for i in items:
            if marker in (i.get("body") or ""):
                return {"number": i.get("number"), "url": i.get("url")}, None
        return None, None

    def file_issue(self, repo: str, title: str, body: str) -> tuple[int | None, str, str | None]:
        """File the issue on `repo` under `gh`'s login: (its number, URL, None), or
        (None, URL or "", why)."""
        made = self._gh(
            "issue", "create", "--repo", repo, "--title", title, "--body-file", "-", stdin=body
        )
        url = _url(made)
        try:
            return int(url.rstrip("/").rsplit("/", 1)[1]), url, None
        except (IndexError, ValueError):
            why = made.stderr.strip() or made.stdout.strip() or f"gh exited {made.returncode}"
            return None, url, f"gh issue create failed: {why}"

    def titles(self, numbers: list[int]) -> list[dict]:
        """Each issue's number, title, state and URL, or its `error` when it can't be read."""
        out = []
        for n in numbers:
            seen = self._view(str(n), "number,title,state,url")
            out.append(seen if seen else {"number": n, "error": f"gh issue view failed on #{n}"})
        return out

    @staticmethod
    def _parent_of(issue: dict) -> int | None:
        parent = issue.get("parent")
        return parent.get("number") if isinstance(parent, dict) else None

    def _set_parent(self, ref: str, parent: int | None, have: int | None) -> str | None:
        """Make `parent` the issue's parent, or remove its parent when `parent` is None and it has
        one: None, or why not. A parent already right is left alone."""
        if have == parent:
            return None
        if have is not None:
            made = self._gh("issue", "edit", ref, "--remove-parent")
            if made.returncode != 0:
                return f"gh issue edit #{ref} --remove-parent failed: {made.stderr.strip()}"
        if parent is not None:
            made = self._gh("issue", "edit", ref, "--parent", str(parent))
            if made.returncode != 0:
                return f"gh issue edit #{ref} --parent {parent} failed: {made.stderr.strip()}"
        return None

    def _comment_once(self, ref: str, seen: dict, comment: str, marker: str) -> str | None:
        """Post `comment` under `marker` unless a comment already holds the marker."""
        if any(marker in (c.get("body") or "") for c in seen.get("comments") or []):
            return None
        said = self._gh("issue", "comment", ref, "--body-file", "-", stdin=f"{marker}\n{comment}")
        if said.returncode != 0:
            return f"gh issue comment failed on #{ref}: {said.stderr.strip()}"
        return None

    def mark(
        self,
        number: int,
        comment: str,
        marker: str,
        parent: int | None = None,
        close: str | None = None,
        label: bool = True,
    ) -> str | None:
        """Record triage on issue `number`: its comment once, the `triaged` label unless `label`
        is false (an issue holding its own seed's entry, 585 R5) and no longer `needs-info`,
        `parent` as its parent when given, and closed for `close` (`completed` or `not planned`)
        when given and still open. None, or why not; safe to rerun."""
        ref = str(number)
        seen = self._view(ref, "number,state,comments,labels,parent")
        if seen is None:
            return f"gh issue view failed on #{number}"
        if err := self._comment_once(ref, seen, comment, marker):
            return err
        names = self._names(seen)
        args = []
        if label and TRIAGED not in names:
            self._labels({TRIAGED})
            args += ["--add-label", TRIAGED]
        if NEEDS_INFO in names:
            args += ["--remove-label", NEEDS_INFO]
        if args:
            made = self._gh("issue", "edit", ref, *args)
            if made.returncode != 0:
                return f"gh issue edit failed on #{number}: {made.stderr.strip()}"
        if parent is not None and (err := self._set_parent(ref, parent, self._parent_of(seen))):
            return err
        if close and seen.get("state") != "CLOSED":
            made = self._gh("issue", "close", ref, "--reason", close)
            if made.returncode != 0:
                return f"gh issue close failed on #{number}: {made.stderr.strip()}"
        return None

    def unmark(self, number: int, comment: str, marker: str) -> str | None:
        """Send issue `number` back to triage: its comment once, no `triaged` label, no parent.
        None, or why not; safe to rerun."""
        ref = str(number)
        seen = self._view(ref, "number,state,comments,labels,parent")
        if seen is None:
            return f"gh issue view failed on #{number}"
        if err := self._comment_once(ref, seen, comment, marker):
            return err
        if TRIAGED in self._names(seen):
            made = self._gh("issue", "edit", ref, "--remove-label", TRIAGED)
            if made.returncode != 0:
                return f"gh issue edit failed on #{number}: {made.stderr.strip()}"
        return self._set_parent(ref, None, self._parent_of(seen))

    def needs_info(self, number: int, comment: str) -> str | None:
        """Ask issue `number`'s author for detail: the comment, unless the last one asking is
        still unanswered, and the `needs-info` label. None, or why not; safe to rerun."""
        ref = str(number)
        seen = self._view(ref, "number,author,comments,labels")
        if seen is None:
            return f"gh issue view failed on #{number}"
        asked = any(NEEDS_INFO_MARKER in (c.get("body") or "") for c in seen.get("comments") or [])
        if not asked or self._replied(seen):
            said = self._gh(
                "issue", "comment", ref, "--body-file", "-",
                stdin=f"{NEEDS_INFO_MARKER}\n{comment}",
            )  # fmt: skip
            if said.returncode != 0:
                return f"gh issue comment failed on #{number}: {said.stderr.strip()}"
        if NEEDS_INFO not in self._names(seen):
            self._labels({NEEDS_INFO})
            made = self._gh("issue", "edit", ref, "--add-label", NEEDS_INFO)
            if made.returncode != 0:
                return f"gh issue edit failed on #{number}: {made.stderr.strip()}"
        return None

    # ------------------------------------------------------------ mirroring

    @staticmethod
    def _wanted(change: dict) -> set[str]:
        """The labels this change should carry: one per group, none for impact while unset."""
        out = {ARCHIVE_LABEL}
        for group in ("tier", "stage", "impact"):
            if change.get(group):
                out.add(f"{group}: {change[group]}")
        return out

    @staticmethod
    def _managed(change: dict) -> set[str]:
        """Every label sync may remove: exactly the names it would ever set. A host's own
        `impact: high` is not one of them."""
        return {f"{g}: {v}" for g, values in change["vocabulary"].items() for v in values}

    @classmethod
    def _labels_held(cls, issue: dict, change: dict) -> bool:
        """Whether the labels sync manages on `issue` are exactly the managed ones the change
        should carry (792 R9). Both sides are cut to `_managed()`: a wanted label it never holds,
        `sdlc` or a value outside the vocabulary, can't be counted on the issue, and would
        otherwise send every rerun down the edit path."""
        have = {lb.get("name") for lb in issue.get("labels") or []}
        managed = cls._managed(change)
        return have & managed == cls._wanted(change) & managed

    def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
        """Labels and blocked-by links brought in line with the change: (done, skipped, error).
        Only managed labels and links to other changes' issues are ever removed."""
        # The project doc's fields are read only when it turns them on.
        extra = ",milestone,projectItems,assignees" if change.get("fields") else ""
        seen = self._view(url, "labels,blockedBy,subIssues" + extra)
        if seen is None:
            return [], [], f"gh issue view failed on {url}"
        have = {lb.get("name") for lb in seen.get("labels") or []}
        wanted = self._wanted(change)
        add = wanted - have
        drop = (have & self._managed(change)) - wanted
        done: list[str] = []
        skipped: list[str] = []
        # A GraphQL connection, `{"nodes": [...], "totalCount": n}`, not a list.
        nodes = (seen.get("blockedBy") or {}).get("nodes") or []
        linked = {str(b.get("number")) for b in nodes}
        wanted_links = set()
        for n in change["depends_on"]:
            ref = self._dependency(n)
            if ref is None:
                skipped.append(f"depends_on {n:03d}: no issue for it yet")
            else:
                wanted_links.add(ref)
        unlink = set()
        for ref in linked - wanted_links:
            other = self._view(ref)
            if other and self._labelled(other):
                unlink.add(ref)  # another change's issue no longer listed; anything else stays

        args = []
        for name in sorted(add):
            args += ["--add-label", name]
        for name in sorted(drop):
            args += ["--remove-label", name]
        for ref in sorted(wanted_links - linked):
            args += ["--add-blocked-by", ref]
        for ref in sorted(unlink):
            args += ["--remove-blocked-by", ref]
        if args:
            self._labels(add)
            edited = self._gh("issue", "edit", url, *args)
            if edited.returncode != 0:
                return done, skipped, f"gh issue edit failed on {url}: {edited.stderr.strip()}"
            done += [f"label {n}" for n in sorted(add)] + [f"unlabel {n}" for n in sorted(drop)]
            done += [f"blocked by #{r}" for r in sorted(wanted_links - linked)]
            done += [f"no longer blocked by #{r}" for r in sorted(unlink)]
        self._fields(url, change, seen, done, skipped)
        self._sub_issues(change, seen, done, skipped)
        return done, skipped, None

    def _sub_issues(self, change: dict, seen: dict, done: list[str], skipped: list[str]) -> None:
        """The change's issue made the parent of every issue on its `closes:` line, so a filer
        follows it; one that left the line goes back to no parent, but only one triage recorded
        (labelled `triaged`): a sub-issue a person added stays. A refusal is skipped, never
        fatal."""
        number = int(change["id"])
        nodes = seen.get("subIssues") or []
        nodes = nodes.get("nodes") or [] if isinstance(nodes, dict) else nodes
        have = {int(s["number"]) for s in nodes if s.get("number") is not None}
        wanted = set(change.get("closes") or [])
        for n in sorted(wanted - have):
            child = self._view(str(n), "number,parent")
            err = (
                f"gh issue view failed on #{n}"
                if child is None
                else self._set_parent(str(n), number, self._parent_of(child))
            )
            (skipped if err else done).append(f"closes #{n}: {err}" if err else f"sub-issue #{n}")
        for n in sorted(have - wanted):
            child = self._view(str(n), "number,labels,parent") or {}
            if TRIAGED not in self._names(child):
                continue
            err = self._set_parent(str(n), None, number)
            (skipped if err else done).append(
                f"closes #{n}: {err}" if err else f"no longer sub-issue #{n}"
            )

    def _fields(
        self, url: str, change: dict, seen: dict, done: list[str], skipped: list[str]
    ) -> None:
        """The project doc's fields made to match the intent exactly, one edit each, so one that
        GitHub refuses (no `project` scope, a milestone that's gone) is skipped and the rest still
        land. A field the doc doesn't turn on isn't in `change["fields"]`, and is never touched."""
        for name, want in (change.get("fields") or {}).items():
            if name == "milestone":
                have = (seen.get("milestone") or {}).get("title")
                target = want[0] if want else None
                if have == target:
                    continue
                args = ["--milestone", target] if target else ["--remove-milestone"]
                what = f"milestone {target}" if target else "no milestone"
            else:
                key, flag = {"project": ("title", "project"), "assignees": ("login", "assignee")}[
                    name
                ]
                items = seen.get("projectItems" if name == "project" else "assignees") or []
                have = {i.get(key) for i in items}
                add, drop = set(want) - have, have - set(want)
                if not add and not drop:
                    continue
                args = [a for v in sorted(add) for a in (f"--add-{flag}", v)]
                args += [a for v in sorted(drop) for a in (f"--remove-{flag}", v)]
                what = " ".join([*(f"+{v}" for v in sorted(add)), *(f"-{v}" for v in sorted(drop))])
                what = f"{name} {what}"
            edited = self._gh("issue", "edit", url, *args)
            if edited.returncode != 0:
                skipped.append(f"{name}: {edited.stderr.strip() or 'gh issue edit failed'}")
            else:
                done.append(what)

    @staticmethod
    def _kept(issue: dict, change: dict) -> str | None:
        """The text from the line `change["keep_from"]` holds alone on, as GitHub holds it, on an
        issue someone filed that the change took (585 R8): what `sync()` and `archive()` never
        rewrite. None with no such line, or none handed over."""
        mark = change.get("keep_from")
        lines = (issue.get("body") or "").splitlines(keepends=True)
        at = next((k for k, ln in enumerate(lines) if mark and ln.rstrip("\r\n") == mark), None)
        return None if at is None else "".join(lines[at:])

    @classmethod
    def _body(cls, issue: dict, change: dict) -> str:
        """The change's rendered body, then, on an issue someone filed, a blank line and the text
        `_kept()` gives, exactly as it was."""
        kept = cls._kept(issue, change)
        return change["body"] if kept is None else f"{change['body'].rstrip(chr(10))}\n\n{kept}"

    def sync(self, change: dict) -> dict:
        """Rewrite the change's issue from its artifacts as they are now. Never creates one; a
        change at `stage: dropped` closes its issue as not planned."""
        if change["error"]:
            return {"error": change["error"]}
        issue = self._change_issue(change)
        if issue is None:
            why = f"no issue {int(change['id'])} labelled {ARCHIVE_LABEL} and marked for it"
            return {"nothing": why}
        url = issue["url"]
        if change["stage"] == "dropped" and change.get("seed_body") is not None:
            return self._give_back(url, issue, change)
        if change["stage"] != "dropped" and issue["state"] == "CLOSED":
            return {"nothing": f"{url} is closed: /sdlc:close has archived it"}
        if change["stage"] != "dropped" and self._labelled(issue, LANDED):
            return {"nothing": f"{url} is {LANDED}: /sdlc:close has archived it"}
        report: dict = {"issue": url, "done": [], "skipped": [], "error": None}
        body = self._body(issue, change)
        edited = self._gh("issue", "edit", url, "--body-file", "-", stdin=body)
        if edited.returncode != 0:
            report["error"] = f"gh issue edit failed on {url}: {edited.stderr.strip()}"
            return report
        report["done"].append("body")
        # A retitled intent retitles its issue; one that matches costs no call. An issue someone
        # filed keeps their title (585 R13).
        title = change.get("issue_title")
        if title and title != issue.get("title") and self._kept(issue, change) is None:
            named = self._gh("issue", "edit", url, "--title", title)
            if named.returncode != 0:
                report["error"] = f"gh issue edit --title failed on {url}: {named.stderr.strip()}"
                return report
            report["done"].append("title")
        done, skipped, err = self._reconcile(url, change)
        report["done"] += done
        report["skipped"] += skipped
        report["error"] = err
        if not err and change["stage"] == "dropped" and issue["state"] != "CLOSED":
            shut = self._gh("issue", "close", url, "--reason", "not planned")
            if shut.returncode != 0:
                report["error"] = f"gh issue close failed on {url}: {shut.stderr.strip()}"
            else:
                report["done"].append("closed as not planned")
        return report

    def _give_back(self, url: str, issue: dict, change: dict) -> dict:
        """A dropped change whose issue was a seed's (558 R13): its own labels and marker off, the
        body core rendered for the seed (`seed_body`), and the issue left open. Safe to rerun."""
        report: dict = {"issue": url, "done": [], "skipped": [], "error": None}
        names = self._names(issue)
        mine = {n for n in names if n == ARCHIVE_LABEL or n.split(": ", 1)[0] in COLOURS
                and ": " in n and n != LANDED}  # fmt: skip
        args = [a for n in sorted(mine) for a in ("--remove-label", n)]
        if (issue.get("body") or "") != change["seed_body"]:
            args += ["--body-file", "-"]
        if args:
            made = self._gh("issue", "edit", url, *args, stdin=change["seed_body"])
            if made.returncode != 0:
                report["error"] = f"gh issue edit failed on {url}: {made.stderr.strip()}"
                return report
        report["done"].append("given back to its seed, open")
        return report

    def _archive_seed(self, change: dict) -> tuple[str | None, str | None]:
        """A dropped change on a seed's issue (558 R13): the issue given back to the seed, open,
        and nothing posted, since the `Drop` commit is the change's record. Its own issue still, or
        given back already by `sync`; anything else is refused, so an unrelated issue is never
        touched."""
        issue = self._view(str(int(change["id"])))
        given = issue is not None and (issue.get("body") or "") == change["seed_body"]
        if issue is None or not (given or self._change_issue(change)):
            return None, f"no issue {int(change['id'])} is {change['name']}'s or its seed's"
        url = issue["url"]
        err = self._give_back(url, issue, change)["error"]
        if err:
            return None, err
        self._settle(change, None, False)
        return url, None

    @staticmethod
    def _key(text: str) -> str:
        """Which artifact a comment holds, by its first line."""
        first = text.split("\n", 1)[0]
        m = COMMENT_RE.match(first)
        return m.group(1) if m else first

    def _holds(self, issue: dict, marker: str, comments: list[str]) -> bool:
        """Whether the issue is archived: closed or `landed`, marked, and with every overflow
        comment, each found by its header, so a person's comment never stands in for an artifact.
        Closed is how GitHub leaves it after the push."""
        posted = {self._key(c.get("body") or "") for c in issue.get("comments") or []}
        return (
            (issue.get("state") == "CLOSED" or self._labelled(issue, LANDED))
            and marker in (issue.get("body") or "")
            and {self._key(c) for c in comments} <= posted
        )

    def _fill_and_close(
        self,
        url: str,
        marker: str,
        comments: list[str],
        have: list[dict],
        reason: str,
        shut: bool,
        land: bool,
    ) -> str | None:
        """Post the comments the issue lacks, then label it `landed` when `land` says GitHub will
        close it on the push, else close it, unless `shut` says it already is; then read it back.
        Why not, or None."""
        posted = {self._key(c.get("body") or "") for c in have}
        for part in comments:
            if self._key(part) in posted:
                continue  # posted by an earlier run that stopped partway
            said = self._gh("issue", "comment", url, "--body-file", "-", stdin=part)
            if said.returncode != 0:
                return f"gh issue comment failed on {url}: {said.stderr.strip()}"
        if not shut and land:
            self._labels({LANDED})
            edited = self._gh("issue", "edit", url, "--add-label", LANDED)
            if edited.returncode != 0:
                return f"gh issue edit failed on {url}: {edited.stderr.strip()}"
        elif not shut:
            closed = self._gh("issue", "close", url, "--reason", reason)
            if closed.returncode != 0:
                return f"gh issue close failed on {url}: {closed.stderr.strip()}"
        # Read it back before anything is deleted: what counts is what GitHub holds, not what was
        # sent.
        if not self._holds(self._view(url) or {}, marker, comments):
            return f"{url} doesn't read back as archived with every artifact"
        return None

    def _landing(self, change: dict) -> bool:
        """Whether a push will close this change's issue, so close only labels it: a shipped
        change, on a repo whose default branch is the base branch close lands on (`base`).
        Otherwise close closes it, and `closed_because` says why for a shipped one."""
        if change.get("stage") == "dropped":
            return False
        if change.get("pull_request"):
            # Its `Close` commit is on the base branch already: GitHub closed the issue as the
            # pull request merged, or as a direct landing's push reached it (682), and close
            # closes one it left open.
            self.closed_because = (
                "its Close commit was pushed to the base branch already"
                if change.get("direct")
                else "its pull request has merged"
            )
            return False
        branch, why = self._default_branch()
        base = change.get("base")
        if branch and branch == base:
            return True
        self.closed_because = (
            f"the default branch is {branch}, not {base}"
            if branch
            else f"couldn't read the default branch: {why}"
        )
        return False

    @staticmethod
    def closed_by(message: str) -> list[int]:
        """The issues a commit message closes once it reaches the default branch: its `Closes #N`
        lines. Reads no network, so `status` can count what a push would close."""
        return [int(n) for n in CLOSING_RE.findall(message)]

    @staticmethod
    def _closing(url: str) -> str:
        """The line GitHub reads on the default branch to close the issue at `url`."""
        return f"Closes #{url.rstrip('/').rsplit('/', 1)[1]}"

    def archive(self, change: dict) -> tuple[str | None, str | None]:
        """(issue URL, None) once an issue holds every artifact, archived; (None, why) not.

        The change goes into the issue it was numbered from. Labels and links are set on the
        way; one GitHub won't set doesn't stop the archive, since the artifacts are what close
        has to have mirrored. A dropped change's issue is closed as not planned. A shipped one's
        is labelled `landed` and left open, with `closes` set for the Close commit, so the push
        closes it as completed; where no push would, close closes it now and `closed_because`
        says why."""
        self.closes = self.closed_because = None
        self.closes_errors = []
        if change["error"]:
            return None, change["error"]
        marker, body, comments = change["marker"], change["body"], change["comments"]
        name = change["name"]
        reason = "not planned" if change.get("stage") == "dropped" else "completed"
        if change.get("stage") == "dropped" and change.get("seed_body") is not None:
            return self._archive_seed(change)
        issue = self._change_issue(change)
        if issue is None:
            return None, (
                f"no issue {int(change['id'])} labelled {ARCHIVE_LABEL} and marked for {name}"
            )
        land = self._landing(change)
        url = issue["url"]
        shut = issue["state"] == "CLOSED"
        if shut:
            self.closed_because = None  # closed already: close closes nothing now
        # An issue is archived by an earlier run only when it holds what close writes: GitHub
        # closes a shipped change's issue as the push reaches it, before close has written it
        # (792 R9), and a dropped change's can be closed by hand or a sync before its reason was
        # written. On an issue someone filed, only the text above their part is compared (585 R8).
        have = issue.get("body") or ""
        kept = self._kept(issue, change)
        above = have if kept is None else have[: len(have) - len(kept)]
        told = above.split() == body.split()
        labelled = reason == "not planned" or self._labels_held(issue, change)
        if self._holds(issue, marker, comments) and (shut or land) and told and labelled:
            # Archived by an earlier run that stopped before deleting.
            self._settle(change, None if shut else self._closing(url), land)
            return url, None
        # Closed but not archived: sync closes a dropped change's issue without the comments.
        # Landed but no push will close it: close it now.
        body = self._body(issue, change)
        edited = self._gh("issue", "edit", url, "--body-file", "-", stdin=body)
        if edited.returncode != 0:
            return None, f"gh issue edit failed on {url}: {edited.stderr.strip()}"
        self._reconcile(url, change)
        have = issue.get("comments", [])
        err = self._fill_and_close(url, marker, comments, have, reason, shut, land)
        if err:
            return None, err
        self._settle(change, self._closing(url) if land and not shut else None, land)
        return url, None

    def _settle(self, change: dict, own: str | None, land: bool) -> None:
        """What becomes of the issues on the change's `closes:` line, once its own is archived. A
        shipped change closes them: a `Closes #N` line each on the Close commit beside its own
        (`closes`) when the push will close them, or closed now where it won't. A dropped one lets
        them go back to triage. One that fails is in `closes_errors` and stays open: it never
        stops close. Every comment is the core's, in `change["texts"]`."""
        lines = [own] if own else []
        self.closes_errors = []
        texts = change.get("texts") or {}
        dropped = change.get("stage") == "dropped"
        for n in change.get("closes") or []:
            if dropped:
                err = self.unmark(
                    n, texts.get("dropped", ""), f"<!-- sdlc:drop:{change['name']} -->"
                )
            elif land:
                lines.append(f"Closes #{n}")
                continue
            else:
                seen = self._view(str(n), "number,state")
                if seen is None:
                    err = f"gh issue view failed on #{n}"
                elif seen.get("state") == "CLOSED":
                    err = None
                else:
                    made = self._gh(
                        "issue", "close", str(n), "--reason", "completed",
                        "--comment", texts.get("fixed", ""),
                    )  # fmt: skip
                    err = (
                        made.stderr.strip() or "gh issue close failed" if made.returncode else None
                    )
            if err:
                self.closes_errors.append(f"#{n}: {err}")
        self.closes = "\n".join(lines) or None


def make(home: Path, cfg: dict) -> Tracker:
    return Tracker(home, cfg)
