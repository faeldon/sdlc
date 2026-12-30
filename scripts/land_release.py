"""land_release — a release through a pull request (534), for a repo whose base branch sets `[git]
land = "pr"`, or whose release is already proposed: one of the ways of landing `closing.py`'s
docstring describes, and that contract is its entry's, `_release_pr()`.

`sdlc.cmd_release()` hands it a `_ReleasePr` and the plan, and it proposes the release commit
(`_propose_release()`), waits on it (`_wait_release()`) or tags what GitHub merged
(`_finish_release()`), or gives the release back to be made locally, which ends a closed one with
`_leave_proposal()` (543). A run on another plan than the one `sdlc.RELEASE_RECORD` says a yes
covered asks first (`_release_agreed()`). It pushes only through `closing.py`'s two pushes:
`sdlc.RELEASE_BRANCH` alone, forced with a lease, by `_propose_release()` and
`_drop_release_branch()`, and the tags of a merged release by `_push_tags()` through `_push_plan()`.

`sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
after, as it does `closing.py`; what this code shares with close is read as `sdlc.closing.<name>`,
so the main lock stays one module's state and a test's stand-in reaches it; `tests/test_modules.py`
holds the line between the three. This repo lists the file in `[review] sensitive`.
"""

from __future__ import annotations

import shlex
import tempfile
from functools import partial
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# ---------------------------------------------------------------- a release through a pull request
#
# `[git] land = "pr"` (534). The release commit is made off the checkout, on the base branch's tip,
# and pushed as `sdlc.RELEASE_BRANCH` alone; there is no local branch, and `sdlc.PROPOSED_REF` keeps
# it. No tag is made before GitHub has merged it, and none on a commit the remote's base branch
# doesn't hold. The finishing run runs no host command: what `prepare` printed is in the record.


class _ReleasePr:
    """What the steps of a release through a pull request share. It has the names of `_Close` that
    the readers of a checkout, its base branch and its remote ask for, so those serve both."""

    def __init__(
        self, main: Path, cfg: dict, land: str, check_only: bool, asked: str | None
    ) -> None:
        self.main, self.cfg, self.land, self.check_only = main, cfg, land, check_only
        self.asked = asked  # `--approved`: the plan its question named, a key
        self.trunk = cfg["git"]["base"] or ""
        self.remote = cfg["release"]["remote"]
        self.entry: dict | None = sdlc.release_proposal(main)
        self.answer: dict | None = None  # the tracker's reading of the pull request
        self.stands: str | None = None  # `run_records.release_state()`'s
        self.tip: str | None = None  # the base branch's commit on the remote
        self.remote_branch: str | None = None  # the release's branch on the remote
        self.plan = None  # `sdlc._Release`, what this run would make
        self.key = ""  # what a yes to this run covers, `_release_covers()`'s
        self.late: list[dict] = []  # what landed after the proposal and before its merge
        self.due: list[dict] = []  # the merged release's units whose tag isn't made
        self.leftover: dict | None = None  # the branch a closed one left, `_release_leftover()`'s
        self.report: dict = {
            "version": None, "next": None, "tag": None, "files": [], "changes": [], "notes": "",
            "refusals": [], "done": [], "skipped": [], "undo": None, "land": "pr",
        }  # fmt: skip

    @property
    def fresh(self) -> bool:
        """Whether no release in flight counts for this run: none was proposed, or its pull request
        was closed unmerged. A first run that stopped before opening one still counts."""
        begins = sdlc.run_records.RELEASE_LIFECYCLE["begins"]
        return self.entry is None or (
            self.stands in begins and self.entry.get("number") is not None
        )


def _release_pr(r: _ReleasePr, refused: list[str], plan, flags: tuple) -> int | None:
    """Take the release one step further through its pull request, or with `--check` say what that
    step is and ask its question, writing nothing, not even a fetch. None when it is a local
    release after all: the key says `local`, and nothing is in flight.

    One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
    base branch, and act on `run_records.release_state()`. `plan(version, unit)` is
    `sdlc._release_plan()`'s, asked only while the release isn't merged, when the version files
    here say what it holds; a bare run asks for the `flags` it was proposed with."""
    table = sdlc.run_records.RELEASE_LIFECYCLE
    unknown = (
        f"[git] land is {r.land!r} on {r.trunk}, and release knows only "
        f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and release again"
    )
    if r.entry is None and r.land not in sdlc.LAND_MODES:
        refused = [*refused, unknown]
    if refused := refused or _release_tracker(r):
        return sdlc.closing._refuse(r, *refused)
    if why := _read_release(r):
        return sdlc.closing._refuse(r, why)
    said = (r.answer or {}).get("state")
    r.stands = sdlc.run_records.release_state(r.entry, said, False)
    if r.stands in table["begins"] and r.land != "pr":
        if r.land != sdlc.LAND_MODES[0]:
            return sdlc.closing._refuse(r, unknown)
        r.leftover = _release_leftover(r)
        return None
    if why := sdlc.closing._read_base(r):
        return sdlc.closing._refuse(r, why)
    if r.stands in table["finishes"]:
        r.report["state"] = r.stands
        return _finish_release(r)
    asked = (r.entry or {}).get("asked") or {}
    if not r.fresh and flags == (None, None):
        flags = (asked.get("version"), asked.get("unit"))
    r.plan = plan(*flags)
    r.plan.asked = {"version": flags[0], "unit": flags[1]}
    r.plan.proposed = True
    r.plan.report.update({k: r.report[k] for k in ("land", "pr") if k in r.report}, undo=None)
    r.report = r.plan.report
    r.key = _release_covers(r, _release_units(r.plan))
    entry = r.entry or {}
    moved = (r.tip, r.key) != (entry.get("base"), entry.get("approved"))
    moved = moved or sdlc.release_unfinished(entry)
    r.stands = sdlc.run_records.release_state(r.entry, said, moved)
    r.report["state"] = r.stands
    if "push" in r.report:
        # The base branch goes through the pull request: only the tag is ever pushed.
        r.report["push"] = {k: v for k, v in r.report["push"].items()
                            if k not in ("branch", "unpushed")}  # fmt: skip
    if r.stands in table["begins"] or r.stands in table["refreshes"]:
        return _propose_release(r)
    return _wait_release(r)


# ------------------------------------------------ what a release reads


def _release_tracker(r: _ReleasePr) -> list[str]:
    """What this repo lacks for a release's pull request: a tracker with both methods that can run
    here, and a remote."""
    target = r.cfg["archive"]["target"]
    found = sdlc.tracker(r.main, r.cfg)
    if not (hasattr(found, "propose") and hasattr(found, "proposal")):
        why = "is proposed already" if r.entry else 'goes through one, by [git] land = "pr"'
        return [f"this release {why}, which needs a tracker that opens pull requests, and "
                f"archive.target {target!r} doesn't: set that to github"]  # fmt: skip
    if why := sdlc.archive_unavailable(r.main, r.cfg):
        return [f"no pull request can be opened or read from here: {why}"]
    if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
        return [f"no remote {r.remote!r} to push {sdlc.RELEASE_BRANCH} to: set release.remote"]
    return []


def _read_release(r: _ReleasePr) -> str | None:
    """Read the release's pull request into `r.answer`, and what it said into the record: why it
    can't be read, or None. A first run that stopped between opening it and recording it finds it
    by the branch, and takes it as its own only when its head is the commit release made. One that
    merged with the commit a remake was about to replace is that commit's release (`was`)."""
    entry = r.entry or {}
    ref = entry.get("number") or (sdlc.RELEASE_BRANCH if entry else None)
    if ref is None:
        return None
    answer = sdlc.tracker(r.main, r.cfg).proposal(ref)
    if entry.get("number") is None:
        ours = answer["state"] in ("open", "merged") and answer["head"] == entry.get("commit")
        if not ours:
            return None
        r.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    elif answer["state"] == "unknown":
        return (
            f"couldn't read pull request #{ref}: {answer['why']}. Nothing was changed; release "
            "again once it can be read"
        )
    was = entry.get("was") or {}
    if answer["state"] == "merged" and answer["head"] == was.get("commit"):
        r.entry = {**r.entry, **was, "was": None}
    if not answer["auto_merge"]:
        # GitHub gives its reason only as auto-merge is asked for.
        answer = {**answer, "why": answer["why"] or (entry.get("seen") or {}).get("why")}
    r.answer = answer
    r.report["pr"] = {k: v for k, v in answer.items() if k not in ("state", "head", "sha")}
    return None if r.check_only else _save_release(r, seen=sdlc.closing._seen(answer))


def _release_units(rel) -> list[dict]:
    """Each unit `rel` releases as the record keeps it."""
    units = []
    for p in rel.picks:
        unit = p["unit"]
        log = [unit["changelog"]] if unit["changelog"] else []
        units.append({
            **{k: p[k] for k in ("name", "version", "next", "tag", "notes")},
            "files": [*unit["version_files"], *log], "paths": unit["paths"],
            "after_bump": p.get("after_bump"), "prepare": p.get("prepare"),
        })  # fmt: skip
    return units


# What of a unit a yes names: its paths and what `prepare` printed are kept beside it.
COVERED = ("name", "version", "next", "tag", "notes", "files", "after_bump", "prepare")


def _release_covers(r: _ReleasePr, units: list[dict]) -> str:
    """The key of what a yes to this run covers: the plan, the branch its pull request goes into,
    where its tag goes, and each change that landed too late for it. "" with nothing planned, which
    no yes gives."""
    if not units:
        return ""
    push = sdlc.closing._push_plan(r.main, r.cfg, "release")
    named = {"units": [{k: u[k] for k in COVERED} for u in units], "base": r.trunk,
             "remote": r.remote, "push": push["on"]}  # fmt: skip
    return sdlc.closing._commands_key({**named, **({"late": r.late} if r.late else {})})


def _release_agreed(r: _ReleasePr) -> bool:
    """Whether a yes covers this run: the one just given, by its key, or the one the record keeps. A
    release with none in flight goes ahead without a key, as a local one does, and never on
    another plan's."""
    if r.asked == r.key:
        return True
    return r.asked is None if r.fresh else r.entry.get("approved") == r.key


# ------------------------------------------------ what a release refuses


def _release_foreign(r: _ReleasePr) -> list[str]:
    """The refusal for a commit on `sdlc-release` that release didn't push, listed; it also sets
    `r.remote_branch`, the one commit the push's lease names. With no release in flight, the commit
    its ref names is release's own too: a closed one's, left there by the local release after it."""
    entry, branch = r.entry or {}, sdlc.RELEASE_BRANCH
    r.remote_branch, why = sdlc.closing._remote_tip(r, branch)
    if why:
        return [why]
    sha, pushed = r.remote_branch, entry.get("pushed")
    if not entry:
        pushed = sdlc._git(r.main, "rev-parse", "--verify", "-q", sdlc.PROPOSED_REF + branch)
    if sha in (None, entry.get("commit"), pushed):
        return []
    said, back = sdlc.closing._others_commits(r, branch, sha, pushed)
    return [
        f"{branch} on {r.remote} holds commits release didn't push, which it never overwrites: "
        f"{said}. Keep what you want of them on a branch of its own, then take them off "
        f"{r.remote} yourself with `{back}`, and release again"
    ]


def _release_unready(r: _ReleasePr) -> list[str]:
    """Everything that stops the release from being proposed or made again, read before a file is
    written: the plan the person saw must be the plan of what the remote holds."""
    ahead = sdlc.closing._local_ahead(r)
    found = ahead + _release_foreign(r)
    if not ahead and sdlc._git(r.main, "rev-parse", f"refs/heads/{r.trunk}") != r.tip:
        found.append(
            f"{r.trunk} is behind {r.remote}'s: `git pull --ff-only {r.remote} {r.trunk}`, and "
            "release again"
        )
    # Once the commit is made its new files leave the disk, so one that is there alone would have
    # its only copy in the pull request.
    if files := r.report["files"]:
        listed = ("--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z", "HEAD", "--")
        known = set(sdlc._git_paths(r.main, *listed, *files) or [])
        if loose := [f for f in files if f not in known and (r.main / f).exists()]:
            found.append(
                f"{', '.join(loose)} isn't committed on {r.trunk}, and the release would take it "
                "off the disk: commit it there or move it away, and release again"
            )
    if why := sdlc.closing._no_rebase_merge(r):
        found.append(why)
    return found


# ------------------------------------------------ proposing a release, or making it again


def _propose_release(r: _ReleasePr) -> int:
    """Make the release commit on the base branch's tip and open its pull request, or bring the
    open one up to date. The record is written before the push and after each step past it, so a
    rerun goes on from any stop, and a commit already made for this base and this plan is the one
    that goes. It is written before the ref moves too: until it names the leftover a closed release
    left, the ref alone does (`_release_foreign()`), and a rerun moves a ref a stop left behind
    (557)."""
    entry = r.entry or {}
    r.report["refusals"] += _release_unready(r)
    made = (entry.get("base"), entry.get("approved")) == (r.tip, r.key)
    made = made and sdlc.closing._held_here(r.main, entry.get("commit"))
    edits = [] if made else sdlc._release_edits(r.plan)
    if r.report["refusals"] and not r.check_only:
        return sdlc.closing._refuse(r)
    if r.check_only:
        names = [*(name for name, _ in edits), *([] if made else ["commit"])]
        return _ask_release(r, [*names, "push branch", "pull request"])
    if not _release_agreed(r):
        return sdlc.closing._refuse(
            r, "this isn't the release the last yes named: run /sdlc:release again, "
            "which shows what changed and asks")  # fmt: skip
    begun = {"number": None, "url": None, "told": None, "seen": {}} if r.fresh else {}
    if why := _save_release(r, **begun) if made else _make_release(r, edits, begun):
        return sdlc.closing._refuse(r, why)
    commit, branch = r.entry["commit"], sdlc.RELEASE_BRANCH
    if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
        return sdlc.closing._refuse(
            r, f"the release's commit is made, but its ref couldn't be moved to it: "
            f"{err}. Nothing is lost: release again")  # fmt: skip
    if r.remote_branch != commit:
        if err := sdlc.closing._push_change(
            r.main, r.remote, branch, commit, r.remote_branch, r.trunk
        ):
            return sdlc.closing._refuse(
                r, f"pushing {branch} failed: {err}. Nothing is lost: release again "
                "once the cause is fixed", *_release_foreign(r))  # fmt: skip
        r.report["done"].append("push branch")
    if err := _save_release(r, pushed=commit, was=None):
        return sdlc.closing._refuse(r, err)
    return _tell_release(r)


def _make_release(r: _ReleasePr, edits: list, begun: dict) -> str | None:
    """Edit the files in the main checkout, as a local release does, make the commit from them, put
    the checkout back, and record it: why not, or None."""
    report, entry = r.report, r.entry or {}
    for i, (name, step) in enumerate(edits):
        if err := step():
            report["skipped"] = [n for n, _ in edits[i:]]
            return f"{name} failed: {err}"
        report["done"].append(name)
    # What `after_bump` staged of the person's own (`git add -A`) is never proposed, nor deleted.
    swept = [f for f in report["files"] if f in r.plan.strays and f not in r.plan.created]
    if swept:
        sdlc._restore_release(r.plan)
        return (f"after_bump staged {', '.join(swept)}, which was here untracked before the "
                "release: commit it, ignore it or move it away, or have the command stage only its "
                "own files, and release again")  # fmt: skip
    commit, why = _release_commit(r)
    sdlc._restore_release(r.plan, built=not why)
    if why:
        return why
    report["done"].append("commit")
    # GitHub may still merge the commit this one replaces, until the push.
    kept = ("commit", "base", "subject", "plan", "approved")
    was = entry.get("was")
    if not begun and entry.get("pushed") and entry["pushed"] == entry["commit"]:
        was = {k: entry[k] for k in kept}
    units = _release_units(r.plan)
    for unit, holder in zip(units, r.plan.holders, strict=True):
        unit["prepared"] = holder.get("prepared")
    return _save_release(
        r, **begun, base=r.tip, commit=commit, pushed=r.remote_branch, subject=r.plan.subject,
        plan=units, approved=r.key, asked=r.plan.asked, was=was,
    )  # fmt: skip


def _release_commit(r: _ReleasePr) -> tuple[str, str | None]:
    """(the release commit on the base branch's tip, why not): the files as the edits left them, in
    an index of its own, so the base branch here never moves and no hook of its commits runs."""
    report = r.report
    if sdlc._git(r.main, "rev-parse", "HEAD") != r.tip:
        return "", (f"{r.trunk} moved while the release's commands ran, so its files were put "
                    "back: release again")  # fmt: skip
    with tempfile.TemporaryDirectory(prefix="sdlc-release-") as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        # Forced: a file `after_bump` staged goes in as a local release takes it, ignored or not.
        for args in (["read-tree", r.tip], ["add", "-f", "--", *report["files"]], ["write-tree"]):
            made = sdlc.closing._git_bytes(r.main, "--literal-pathspecs", *args, env=env)
            if made.returncode:
                break
    if not made.returncode:
        tree = made.stdout.decode("utf-8").strip()
        said = ("-m", r.plan.subject, "-m", report["notes"])
        made = sdlc.closing._git_bytes(r.main, "commit-tree", tree, "-p", r.tip, *said)
    if made.returncode:
        return "", f"commit failed: {made.stderr.decode('utf-8', 'replace').strip()}"
    return made.stdout.decode("utf-8").strip(), None


def _tell_release(r: _ReleasePr) -> int:
    """Open or update the pull request for the commit just pushed, and record it."""
    entry, report = r.entry, r.report
    body = (
        f"Merge it with *Rebase and merge*. The next `/sdlc:release` then tags the merged commit "
        f"{_tags_of(entry['plan'])}: a squash or a merge commit leaves the tag to be made by hand."
        f"\n\n{report['notes']}\n"
    )
    fresh = entry.get("told") != r.key
    said = sdlc.tracker(r.main, r.cfg).propose({
        "branch": sdlc.RELEASE_BRANCH, "base": r.trunk, "sha": entry["commit"],
        "title": entry["subject"] if fresh else None,
        "body": body[: sdlc.ISSUE_LIMIT] if fresh else None,
    })  # fmt: skip
    if said["error"]:
        return sdlc.closing._refuse(
            r, f"{sdlc.RELEASE_BRANCH} is pushed, but its pull request isn't up to "
            f"date: {said['error']}. Nothing is lost: release again")  # fmt: skip
    pr = {k: said[k] for k in ("number", "url", "auto_merge", "why")}
    seen = {"state": "open", "head": entry["commit"], "sha": None, **pr}
    err = _save_release(
        r, number=pr["number"], url=pr["url"], told=r.key, seen=sdlc.closing._seen(seen)
    )
    if err:
        return sdlc.closing._refuse(r, err)
    report["done"].append("pull request")
    r.stands = sdlc.run_records.release_state(r.entry, "open", False)
    report.update(state=r.stands, pr={**report.get("pr", {}), **pr})
    return _said_waiting(r)


def _said_waiting(r: _ReleasePr) -> int:
    """Report a release that waits: what moves it on, GitHub by itself or a person, and that it has
    no tag yet."""
    tags = _tags_of(r.entry["plan"])
    if r.report["pr"].get("auto_merge"):
        how = "GitHub merges it once the repo's rules pass"
    else:
        how = f"auto-merge is off: once it is approved and its checks pass, {sdlc.BY_HAND_MERGE}"
    r.report["then"] = f"No tag was made yet. {how}; then /sdlc:release tags its commit {tags}"
    return sdlc.closing._emit(r.report, 0)


def _wait_release(r: _ReleasePr) -> int:
    """Say how the pull request stands: nothing here waits on release, so nothing is made."""
    if why := _release_foreign(r):
        return sdlc.closing._refuse(r, *why)
    if r.check_only:
        r.report.update(asks=False, question=None, preview=None, approves=None)
    return _said_waiting(r)


# ------------------------------------------------ once a release has merged


def _merged_wrong(r: _ReleasePr) -> str | None:
    """How the release merged, when it isn't as it was proposed, or None: one commit with one
    parent and the release's own subject, which a squash of one commit adds `(#N)` to, from the
    commit release pushed and holding the files it proposed. `--check` leaves the files out, since
    working them out writes to git's object store."""
    main, entry, sha = r.main, r.entry, r.answer["sha"]
    pr = f"#{entry['number']}"
    parents = (sdlc._git(main, "rev-list", "--parents", "-n", "1", sha) or "").split()[1:]
    subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
    if len(parents) != 1:
        return f"{pr} was merged with a merge commit ({sha[:10]} {subject!r})"
    if r.answer["head"] != entry["commit"]:
        return (f"{pr} merged with {str(r.answer['head'])[:10]} as its head, which isn't the "
                "commit release pushed")  # fmt: skip
    if subject != entry["subject"]:
        return f"{pr} was squashed into another commit ({sha[:10]} {subject!r})"
    if r.check_only:
        return None
    tree, why = sdlc.closing._replayed(main, entry["commit"], entry["base"], parents[0])
    if why:
        return why
    if tree != sdlc._git(main, "rev-parse", f"{sha}^{{tree}}"):
        return f"{sha[:10]} on {r.trunk} doesn't hold the files {pr} proposed"
    return None


def _landed_late(r: _ReleasePr) -> list[dict]:
    """Each change that landed after the release was proposed and before it merged, so its changelog
    and notes lack it: its name, impact and note, and the tags of the units it touches. One that
    touches no released unit is another release's."""
    github = sdlc.ids_mode(r.main, r.cfg) == "github"
    found = []
    for rec in sdlc.closed_changes(r.main, r.entry["base"], f"{r.answer['sha']}^"):
        paths = sdlc.change_paths(r.main, rec) if any(u["name"] for u in r.entry["plan"]) else []
        tags = [u["tag"] for u in r.entry["plan"]
                if not u["name"] or sdlc.risk_paths(paths, u["paths"])]  # fmt: skip
        if tags:
            found.append({"name": rec["name"], "impact": rec["impact"] or "no impact", "tags": tags,
                          "note": sdlc.release_note(rec, github)})  # fmt: skip
    return found


def _notes_of(r: _ReleasePr, unit: dict) -> str:
    """A unit's notes for its tag: the approved ones, with each late change's in its group."""
    return sdlc.late_notes(unit["notes"], [c for c in r.late if unit["tag"] in c["tags"]])


def _said_late(r: _ReleasePr) -> str:
    """The late changes, each with its impact, and any unit whose bump they are over."""
    said = ", ".join(f"{c['name']} ({c['impact']})" for c in r.late)
    said += ", which landed after it was proposed, so its changelog lacks "
    said += "them" if len(r.late) > 1 else "it"
    for unit in r.entry["plan"]:
        impacts = [c["impact"] for c in r.late if unit["tag"] in c["tags"]]
        needs = sdlc.next_version(unit["version"], impacts)[1]
        if needs and sdlc._semver(needs) > sdlc._semver(unit["next"]):
            said += f" (their impact is higher than {unit['tag']}'s bump, which would be {needs})"
    return said


def _release_landed(r: _ReleasePr) -> list[str]:
    """What stops a merged release from being tagged, and with none, `r.due`, `r.late` and the key
    of what a yes must cover. `--check` never fetches, so of a merge this repo doesn't hold yet it
    finds nothing, and the run does."""
    main, entry, sha = r.main, r.entry, r.answer["sha"]
    r.due, r.late = entry["plan"], []
    r.key = _release_covers(r, entry["plan"])
    if ahead := sdlc.closing._local_ahead(r):
        return ahead
    if not sdlc.closing._held_here(main, sha):
        return [] if r.check_only else [
            f"GitHub says #{entry['number']} merged as {sha}, which {r.remote}'s {r.trunk} "
            "doesn't hold"
        ]  # fmt: skip
    if sdlc.closing._held_here(main, r.tip) and sha not in (
        sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{r.tip}") or ""
    ):
        return [f"{sha[:10]} isn't on {r.trunk}'s own line, so no tag may name it"]
    tags = [u["tag"] for u in entry["plan"]]
    at = {t: sdlc._git(main, "rev-parse", "-q", "--verify", f"refs/tags/{t}^{{commit}}")
          for t in tags}  # fmt: skip
    if others := [t for t, commit in at.items() if commit not in (None, sha)]:
        return [f"{' and '.join(others)} names another commit than {sha[:10]}, which #"
                f"{entry['number']} merged as: `git tag -d` it if it is wrong, and release again"
                ]  # fmt: skip
    r.due = [u for u in entry["plan"] if at[u["tag"]] is None]
    # With every tag made, nothing is left to list: what a yes named, if one did, stands.
    r.late = _landed_late(r) if r.due else entry.get("late") or []
    r.key = _release_covers(r, entry["plan"])
    if not r.due or not (why := _merged_wrong(r)):
        return []
    if not r.check_only:
        _save_release(r, seen=sdlc.closing._seen(r.answer, problem="shape"))
    tag = " && ".join(
        "git tag -a " + shlex.join([u["tag"], "-m", u["tag"], "-m", _notes_of(r, u), sha])
        for u in r.due
    )
    late = f" It came with {_said_late(r)}: the command's notes list it." if r.late else ""
    return [f"{why}. Nothing was tagged and no branch moved.{late} If that commit is the release, "
            f"tag it yourself, and /sdlc:release does the rest: {tag}"]  # fmt: skip


def _finish_release(r: _ReleasePr) -> int:
    """Tag the release GitHub has merged: bring the base branch here to the remote's, tag the merged
    commit, never another, with the approved notes, push the tag when `git.push` names release, and
    remove the branch and the record. It runs no host command, and a rerun picks up where a stop
    left it, a tag that names the merged commit taken as made."""
    entry, report, main = r.entry, r.report, r.main
    units, sha = entry["plan"], r.answer["sha"]
    report["files"] = list(dict.fromkeys(f for u in units for f in u["files"]))
    report["push"] = {k: v for k, v in sdlc.closing._push_plan(main, r.cfg, "release").items()
                      if k not in ("branch", "unpushed")}  # fmt: skip
    refusals = _release_landed(r)
    notes = [_notes_of(r, u) for u in units]
    if units[0]["name"]:
        report["units"] = [{**{k: u[k] for k in ("name", "version", "next", "tag")}, "notes": n}
                           for u, n in zip(units, notes, strict=True)]  # fmt: skip
        report["notes"] = "\n\n".join(f"{u['name']} {u['next']}:\n{n}"
                                      for u, n in zip(units, notes, strict=True))  # fmt: skip
    else:
        report.update({k: units[0][k] for k in ("version", "next", "tag")}, notes=notes[0])
    if refusals:
        return sdlc.closing._refuse(r, *refusals)
    made: list[str] = []
    steps = [("fast-forward", partial(sdlc.closing._move_base, r))]
    steps += [(sdlc._step_label(u, "tag"),
               partial(sdlc._make_tag, main, made, u["tag"], _notes_of(r, u), sha))
              for u in r.due]  # fmt: skip
    if r.check_only:
        pushes = ["push"] if report["push"]["on"] else []
        return _ask_release(r, [*(name for name, _ in steps), *pushes, "delete branch"])
    if not _release_agreed(r):
        why = f"{entry['subject']} merged with {_said_late(r)}" if r.late else (
            "where its tag goes isn't what the last yes named")  # fmt: skip
        return sdlc.closing._refuse(
            r, f"{why}. Nothing was tagged: run /sdlc:release again, and it asks"
        )
    if err := _save_release(r, approved=r.key, late=r.late):
        return sdlc.closing._refuse(r, err)
    for i, (name, step) in enumerate(steps):
        if err := step():
            report["skipped"] = [n for n, _ in steps[i:]]
            return sdlc.closing._refuse(r, f"{name} failed: {err}")
        report["done"].append(name)
    _note_release(r)
    _push_tags(r)
    _drop_release_branch(r)
    _forget_release(main, report)
    report["retro_due"] = sdlc.retro_due(main, r.cfg)
    return sdlc.closing._emit(report, 0)


def _note_release(r: _ReleasePr) -> None:
    """Keep what `prepare` built for the proposal on each tag, only when the merged commit holds the
    very files it was built from: anything else on the base branch by then isn't in that build."""
    units = [u for u in r.entry["plan"] if u["prepare"]]
    if not units:
        return
    trees = [sdlc._git(r.main, "rev-parse", f"{c}^{{tree}}")
             for c in (r.entry["commit"], r.answer["sha"])]  # fmt: skip
    if trees[0] != trees[1]:
        r.report["prepared_stale"] = (
            f"{r.trunk} moved between the proposal and the merge, so what release.prepare built is "
            "of other files than the tag's: publish shows nothing prepared"
        )
        return
    for unit in units:
        holder = {"prepared": unit.get("prepared")}
        sdlc._note_prepared(r.main, unit["tag"], holder)
        if "note_error" in holder:
            r.report["note_error"] = holder["note_error"]


def _push_tags(r: _ReleasePr) -> None:
    """Push the release's tags, and never the base branch, when `git.push` names release. One the
    remote refuses is said, and publish pushes it."""
    plan = sdlc.closing._push_plan(r.main, r.cfg, "release")
    if not plan["on"]:
        return
    for unit in r.entry["plan"]:
        if err := sdlc.closing._push(r.main, r.remote, f"refs/tags/{unit['tag']}"):
            r.report["push_failed"] = f"{err}; /sdlc:publish pushes it"
            return
    r.report["done"].append("push")


def _drop_release_branch(r: _ReleasePr) -> None:
    """Delete the release's branch on the remote, unless GitHub did: with a lease naming the commit
    release itself pushed, so a commit anyone pushed there since is left and said. Called once a
    release has merged, and by the local release after a closed one, on a yes that named it."""
    if why := _release_foreign(r):
        r.report["branch_left"] = why[0]
    elif r.remote_branch:
        branch = sdlc.RELEASE_BRANCH
        if err := sdlc.closing._push_change(r.main, r.remote, branch, "", r.remote_branch, r.trunk):
            r.report["branch_left"] = f"{branch} couldn't be deleted from {r.remote}: {err}"
        else:
            r.report["done"].append("delete branch")


def _release_leftover(r: _ReleasePr) -> dict | None:
    """The branch a proposal that ended unmerged left on the remote, as the local release after it
    is about to be made (543), or None with none there: `deletes`, the words its question adds,
    and `approves`, the key a yes to them gives back; or `why` it stays. Its `command` removes it,
    None when it couldn't be read. Deleted only when the commit there is release's own, GitHub said
    its pull request is closed (it has a `number`), and `git.push` names release."""
    entry, branch, remote = r.entry or {}, sdlc.RELEASE_BRANCH, r.remote
    foreign = _release_foreign(r)
    sha, number = r.remote_branch, entry.get("number")
    if sha is None and not foreign:
        return None
    left = {"branch": branch, "remote": remote, "sha": sha, "number": number}
    push, why, command = sdlc.closing._push_plan(r.main, r.cfg, "release"), None, None
    if sha is None:
        why = " ".join(foreign[0].split())
    else:
        command = f"git push --force-with-lease={branch}:{sha} {remote} :refs/heads/{branch}"
        if foreign:
            # The remote's base isn't read on this path (`r.tip`), so the one here stands for it. A
            # push the record missed leaves release's own commit as its `commit` alone.
            ours = (entry.get("commit"), f"refs/heads/{r.trunk}")
            said, _ = sdlc.closing._others_commits(r, branch, sha, entry.get("pushed"), *ours)
            why = (f"it holds commits release didn't push: {said}. Keep what you want of them on a "
                   "branch of its own first")  # fmt: skip
        elif number is None:
            why = "release knows no pull request of it, so none that GitHub says is closed"
        elif not push["on"]:
            why = push["off_because"]
    deletes = None if why else (
        f"delete {branch} from {remote}, where #{number}, closed without merging, left it"
    )  # fmt: skip
    approves = sdlc.closing._commands_key(left) if deletes else None
    return {**left, "deletes": deletes, "why": why, "command": command, "approves": approves}


def _leave_proposal(r: _ReleasePr, report: dict) -> None:
    """End a proposal that never merged, its release now made here (543), in that release's
    `report`: delete the branch it left when the yes named that and `git.push` names release, else
    say why it stays and what removes it, and forget the proposal. Nothing here fails the release,
    which is made."""
    r.report, left, keep = report, r.leftover, None
    if left:
        why = left["why"] or "no yes named its deletion"
        agreed = left["approves"] is not None and r.asked == left["approves"]
        if agreed and sdlc.closing._push_plan(r.main, r.cfg, "release")["on"]:
            _drop_release_branch(r)
            why = report.pop("branch_left", None)
            if why:  # read again: a commit pushed since is why, and the command names the tip now
                left = _release_leftover(r)
                why = left and (left["why"] or " ".join(why.split()))
        if why:
            entry = r.entry or {}
            # A run stopped between its push and recording it leaves `commit` alone.
            ours = [s for s in (entry.get("pushed"), entry.get("commit")) if s]
            keep = left["sha"] if left["sha"] in ours else next(iter(ours), None)
            where = "may still be" if left["command"] is None else "is still"
            report["branch_left"] = f"{left['branch']} {where} on {left['remote']}: {why}"
            if left["command"]:
                report["branch_left"] += f". Remove it with `{left['command']}`"
    _forget_release(r.main, report, keep)


def _save_release(r: _ReleasePr, **more) -> str | None:
    """Set the release's record, `r.entry` with `more` laid on: why not, or None. Under
    `_main_lock()`, by temp file and replace, so no reader sees half of it."""
    common = sdlc.git_common_dir(r.main)
    r.entry = {**(r.entry or {}), **more}
    if common is None:
        return "no git common dir to keep the release in"
    try:
        with sdlc.closing._main_lock(r.main):
            sdlc._replace_json(common, common / sdlc.RELEASE_RECORD, r.entry)
    except OSError as e:
        return f"the release couldn't be recorded: {e}"
    return None


def _forget_release(main: Path, report: dict, keep: str | None = None) -> None:
    """Remove the release's record and its ref: a failure is said, never refused, since the release
    is over. With `keep`, release's own commit on a branch left on the remote, the ref stays on it,
    so the next proposal knows it for release's own (`_release_foreign()`)."""
    common = sdlc.git_common_dir(main)
    try:
        with sdlc.closing._main_lock(main):
            if common:
                (common / sdlc.RELEASE_RECORD).unlink(missing_ok=True)
    except OSError as e:
        report["proposal_left"] = f"its record couldn't be removed: {e}"
    ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    if keep:
        sdlc._git(main, "update-ref", ref, keep)
    elif sdlc._git(main, "rev-parse", "--verify", "-q", ref):
        sdlc._git(main, "update-ref", "-d", ref)


# ------------------------------------------------ a release's question


def _tags_of(units: list[dict]) -> str:
    return ", ".join(u["tag"] for u in units)


def _release_question(r: _ReleasePr) -> str:
    """The question release's WAIT asks for this run, word for word: everything the run does, and
    everything a later run does without asking again."""
    entry, base, remote, branch = r.entry or {}, r.trunk, r.remote, sdlc.RELEASE_BRANCH
    pr = f"#{entry.get('number')}"
    pushes = sdlc.closing._push_plan(r.main, r.cfg, "release")["on"]
    if r.plan is None:
        late = f", with {_said_late(r)}" if r.late else ""
        noted = " with notes that list " + ("them" if len(r.late) > 1 else "it") + " too"
        tag = f"tag the merged commit {_tags_of(entry['plan'])}{noted if late else ''}"
        tag += (f", push that tag to {remote} and delete {branch} there" if pushes else
                f", which stays here for /sdlc:publish to push, and delete {branch} from {remote}"
                )  # fmt: skip
        return (f"Finish {entry['subject']}, merged as {pr}{late}: fast-forward {base} to "
                f"{remote}'s, {tag}? (yes / no)")  # fmt: skip
    units, subject = _release_units(r.plan), r.plan.subject
    files = list(dict.fromkeys(f for u in units for f in u["files"]))
    ran = [u[k] for k in ("after_bump", "prepare") for u in units if u[k]]
    asked, how = f"{subject}: ", f"and open a pull request into {base}"
    if r.fresh and entry:
        asked = f"{pr} was closed without merging. {subject} afresh: "
    elif entry.get("number"):
        asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
        how = f"with a lease and update {pr}, into {base}"
    elif r.remote_branch and r.remote_branch != entry.get("commit"):
        # No pull request yet: a leftover there, the first run's or one stopped before its push
        # (558 R23), is what the push replaces.
        how = f"in place of `{r.remote_branch[:7]}`, which an earlier release left there, {how}"
    asked += f"set it in {' and '.join(files)}, " if len(units) == 1 else (
        f"set them in {' and '.join(files)}, ")  # fmt: skip
    asked += "".join(f"run {command}, " for command in ran)
    tags = _tags_of(units)
    last = (f"tags the merged commit {tags}, pushes that tag to {remote} and deletes {branch} there"
            if pushes else f"tags the merged commit {tags}, which stays here for /sdlc:publish to "
            f"push, and deletes {branch} from {remote}")  # fmt: skip
    other = "release one unit alone" if len(units) > 1 else "release as another version"
    return (
        f'{asked}commit "{subject}" with these notes on a branch of its own, push it to {remote} '
        f"as {branch} {how}, which GitHub merges by rebase once its rules pass? No tag is made "
        f"yet. A later /sdlc:release does the rest without asking: while it waits, if {base} "
        f"moved, it makes that commit again{' (running those commands again)' if ran else ''} and "
        f"pushes it to {branch} with a lease; once merged, it fast-forwards {base} to {remote}'s, "
        f"{last}. (yes / {other} / no)"
    )


def _ask_release(r: _ReleasePr, names: list[str]) -> int:
    """`--check`'s end: the steps the run would take, `names`, and its question, whether it needs
    asking (`asks`) and what its yes is shown (`preview`)."""
    report = r.report
    report["skipped"] = [f"{name} (--check)" for name in names]
    if report["refusals"]:
        return sdlc.closing._emit(report, 1)
    if r.plan is not None and (cases := sdlc._release_cases(r.main)) is not None:
        report["cases"] = cases
    report["asks"] = r.fresh or r.entry.get("approved") != r.key
    asked = dict.fromkeys(("question", "preview", "approves"))
    if report["asks"]:
        units = r.entry["plan"] if r.plan is None else _release_units(r.plan)
        # First, so long notes never cut them off.
        lines = [f"Tag, once merged: {_tags_of(units)}", f"Files: {', '.join(report['files'])}"]
        lines += ["", *report["notes"].splitlines()]
        asked = {"question": _release_question(r), "approves": r.key,
                 "preview": sdlc._preview_cut("\n".join(lines), None)}  # fmt: skip
    report.update(asked)
    return sdlc.closing._emit(report, 0)
