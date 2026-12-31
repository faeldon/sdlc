"""land_change — a change's landing through a pull request (527), and its direct landing (682), for
a repo whose base branch sets `[git] land = "pr"`: one of the ways of landing `closing.py`'s
docstring describes, and that contract is its entry's, `_close_pr()`.

`sdlc.closing.cmd_close()` hands such a change to `_close_pr()`, which proposes it (`_propose()`),
waits on it, or finishes it once GitHub merged it (`_finish()`, whose steps are
`_finish_steps()`), or, on `yes, land it directly` (682), pushes its `Close` to the base branch
itself and then finishes it (`_land_direct()`). A local close runs none of it, and `cmd_pr_check()`
says what a repo needs first. A drop where changes land that way makes no commit at all
(`_close_apart()`): its issue is the record, and `sdlc.KEPT_REF` keeps its commits. On a change's
branch that may be a teammate's: plain commits on top of what close pushed are folded into the
change's own commit first (`_folded()`, 533), only behind a yes that named each (`_agreed()`), and
any other is refused (`_sort_fixups()`). It pushes only through `closing.py`'s two pushes: the
change's own branch, forced with a lease, by `_propose()` through `_push_change()`, and a direct
landing's `Close` to the base branch by `_push_direct()` through `_push()`.

A later run, by `run_records.proposal_state()`, waits, brings the branch up to date, or finishes
it once GitHub merged it by rebase, committing and pushing nothing. While it waits, the `Close`
commit is only on the remote branch and under `PROPOSED_REF`, never on the local branch, whose
folder every reader needs; `PROPOSALS` says how far close got, and close decides from it and its
own reading alone, while `status` and the board also say what GitHub says now (`proposal_said()`,
a reading close never names). `sdlc.py checkout` rebuilds that record on another machine
(`cmd_checkout()`). One yes covers the later runs unless what it named changed (`_covered()`,
`_question()`). A factory train proposes this way, one change at a time (`landing._pr_propose()`).
Where the base branch's `[git] direct` names a role the account holds, close also offers `yes,
land it directly` (682, `_land_direct()`): its `Close` recorded as `direct` in `PROPOSALS`, pushed
unforced to the base branch, then finished as a merged one is. A train begun on the landing's
`yes, land directly` closes each change it didn't add through that way instead (686,
`landing._direct_close()`), handing close the key its `--check` printed.

`sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
after, as it does `closing.py`; what this code shares with close is read as `sdlc.closing.<name>`,
so the main lock stays one module's state and a test's stand-in reaches it; `tests/test_modules.py`
holds the line between them. This repo lists the file in `[review] sensitive`.
"""

from __future__ import annotations

import json
import re
import subprocess
import tempfile
from datetime import UTC, datetime, timedelta
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# ---------------------------------------------------------------- landing through a pull request


def _step_register(c: sdlc.closing._Close) -> str | None:
    """Through a pull request, with the register on GitHub issues (558): once GitHub has merged,
    file and retire what the change holds, as a local close does before its commit, under the
    lock and R8's record, so a rerun after any stop writes nothing twice: each id given a held
    entry is recorded before the first write (739), and the report names it as the entry has it."""
    register = sdlc.register_of(c.main)
    try:
        plan = _pr_register(c, c.trunk)
    except OSError as e:
        return f"the register can't be read: {e}. Close again once it can"
    if plan["refusals"]:
        return "; ".join(plan["refusals"])
    sdlc.register_github.give(c.main, c.branch, plan["fresh"])
    _, why = register.write(c.main, plan)
    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    c.report["register_issues"] = plan.get("issues") or []
    renumbered = sdlc.closing._composed(plan["renumbered"], plan.get("renamed") or {})
    sdlc.closing._say_renumbered(c.report, renumbered, True)
    return f"the register on GitHub issues wasn't all written ({why}): close again" if why else None


def _close_pr(c: sdlc.closing._Close) -> int:
    """Take the change one step further through its pull request, or with `--check` say what that
    step is and ask its question, writing nothing here: all it fetches is what others pushed to the
    change's own branch, into a folder it removes (`_read_fixups()`), never the base branch.

    One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
    base branch, read what others pushed to the change's own (`_read_fixups()`), and act on
    `run_records.proposal_state()`: none or `stale` proposes the change (`_propose()`), `proposed`
    waits (`_wait()`), `merged` finishes (`_finish()`), `closed` says the two ways on
    (`_say_closed()`). A dropped change withdraws its pull request first (`_close_dropped()`). Every
    stop is safe to run again: the record says how far it got, and the remote and GitHub are read
    before they are written. With nothing proposed and `--way direct`, it lands the change directly
    instead (`_land_direct()`, 682), and a rerun on that record finishes it (`_resume_direct()`)."""
    c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
    if c.report["refusals"]:
        return sdlc.closing._emit(c.report, 1)
    if c.kind == "dropped":
        return _close_dropped(c)
    if c.way == "direct" and (why := _direct_unasked(c)):
        return sdlc.closing._refuse(c, why)
    if not sdlc.closing._checkout_refusals(c):
        c.report["refusals"] += _tracker_refusals(c)
    if c.report["refusals"] or (why := _read_proposal(c)):
        return sdlc.closing._refuse(c, *([] if c.report["refusals"] else [why]))
    # A fixed bug its `Close` commit recorded as unknown, named by every later run (792 R13).
    if c.entry is not None:
        sdlc.closing.unknown_fixes(c, c.entry.get("direct") or c.entry.get("close"))
    # What `--check` shows, read before the fetch. Only what a yes named is ever recorded as
    # approved or run (`_agreed()`), whatever the fetch, here or anyone's, brings.
    c.shown = _plans(c)
    if why := sdlc.closing._read_base(c):
        return sdlc.closing._refuse(c, why)
    entry = c.entry or {}
    commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    said = (c.answer or {}).get("state")
    if said not in ("merged", "closed") and not entry.get("direct"):
        _read_fixups(c)
    shifted = (c.tip, commit) != (entry.get("base"), entry.get("commit")) or c.fold is not None
    moved = shifted or _unfinished(entry)
    c.state = sdlc.run_records.proposal_state(c.entry, said, moved)
    c.report["state"] = c.state
    if c.state == "stale" and not shifted:
        # Stale only because close's own push or text was left unfinished (588): what a rerun
        # finishes as the yes already saw it, which a resuming landing train may go on to.
        c.report["unfinished"] = True
    if c.answer:
        c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
    _say_pr_gate(c)
    if c.tidy and c.state != "merged":
        return sdlc.closing._refuse(
            c, f"--unrecorded: {c.branch}'s pull request is {c.state}, not merged"
        )
    if c.check_only:
        return _check_pr(c)
    table = sdlc.run_records.PROPOSAL_LIFECYCLE
    if c.state == "direct":
        return _resume_direct(c)
    if c.state is None and c.way == "direct":
        return _land_direct(c)
    if c.state is None or c.state in table["refreshes"]:
        return _propose(c)
    if c.state in table["finishes"]:
        return _finish(c)
    return _wait(c) if c.state == "proposed" else _say_closed(c)


def _unfinished(entry: dict) -> bool:
    """Whether a proposal's last run stopped before its branch was pushed or its text sent."""
    return (entry.get("pushed"), entry.get("told")) != (entry.get("close"), entry.get("commit"))


def _number(c: sdlc.closing._Close) -> str:
    return c.branch.split("-")[0]


# What a named check reads on a proposed change (708 R6): `PR_CHECK_STATES`, each check's; and
# `pr_gate`, all of them as the landing's gate.
PR_CHECK_STATES = ("passing", "failing", "pending", "missing", "unknown")


def _say_pr_gate(c: sdlc.closing._Close) -> None:
    """For a proposed change, where the base branch names `[git] pr_checks`, its report's
    `pr_checks` and `pr_gate` (`pr_gate()`), read on the commit close pushed (708 R6): what the
    factory's `wait` step takes as the gate. Nothing is read from GitHub that close hadn't."""
    if not c.entry or c.entry.get("direct"):
        return
    at = sdlc._config_at(c.main, f"refs/heads/{c.trunk}")
    named = (at or {}).get("git", {}).get("pr_checks") or []
    if named:
        c.report["pr_checks"], c.report["pr_gate"] = pr_gate(named, c.answer, c.entry.get("pushed"))
        c.report["pr_check_links"] = pr_check_links(named, c.answer, c.entry.get("pushed"))


def pr_check_links(named: list[str], answer: dict | None, pushed: str | None) -> dict[str, str]:
    """Each of the base branch's `pr_checks`, `named`, the tracker's `answer` gives its own link
    (its `check_links`, 688), as text: none unless the pull request was read on `pushed`, the
    commit close pushed, as `pr_gate()` reads its states. Pure."""
    links = (answer or {}).get("check_links")
    read = (answer or {}).get("state") in ("open", "merged", "closed")
    if not read or not pushed or answer.get("head") != pushed or not isinstance(links, dict):
        return {}
    return {n: links[n] for n in named if isinstance(links.get(n), str)}


def pr_gate(named: list[str], answer: dict | None, pushed: str | None) -> tuple[dict, str]:
    """(each of the base branch's `pr_checks`, `named`, by its state, the gate) for a pull request
    as the tracker's `answer` reads it (708 R6). Every check is `unknown` when the pull request
    couldn't be read, its head isn't `pushed`, the commit close pushed, or the tracker gives no
    `check_runs`; else its word there, or `missing`. The gate is `passed` only when every one is
    `passing`, `red` when one is `failing`, else `waiting`. Pure."""
    runs = (answer or {}).get("check_runs")
    read = (answer or {}).get("state") in ("open", "merged", "closed")
    if not read or not pushed or answer.get("head") != pushed or not isinstance(runs, dict):
        states = dict.fromkeys(named, "unknown")
    else:
        states = {name: runs.get(name, "missing") for name in named}
        states = {n: s if s in PR_CHECK_STATES else "unknown" for n, s in states.items()}
    if named and all(s == "passing" for s in states.values()):
        return states, "passed"
    return states, "red" if "failing" in states.values() else "waiting"


# ------------------------------------------------ what it reads


def _tracker_refusals(c: sdlc.closing._Close) -> list[str]:
    """What this repo lacks for a pull request, read here alone: a tracker with both methods, the
    change's number from it, and a remote. Sets `c.remote`."""
    c.remote = c.cfg["release"]["remote"]
    target = c.cfg["archive"]["target"]
    found = sdlc.tracker(c.main, c.cfg)
    if not (hasattr(found, "propose") and hasattr(found, "proposal")):
        return [f'[git] land = "pr" needs a tracker that opens pull requests, and '
                f"archive.target {target!r} doesn't: set that to github, or land to local"
                ]  # fmt: skip
    if sdlc.ids_mode(c.main, c.cfg) != "github":
        return ['[git] land = "pr" needs changes numbered by GitHub\'s issues, which its pull '
                f"request closes, and archive.target {target!r} doesn't number them"]  # fmt: skip
    if sdlc._git(c.main, "remote", "get-url", c.remote) is None:
        return [f"no remote {c.remote!r} to push {c.branch} to: set release.remote"]
    return []


def _read_proposal(c: sdlc.closing._Close) -> str | None:
    """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
    begun to finish the change the record's own reading stands. A first run that stopped between
    opening the pull request and recording it finds it by the branch, and takes it as its own when
    its head is the commit close pushed, or it is open: others may have pushed on top since, and
    `propose()` would bring that one up to date. One a checkout recorded (535) has the link and no
    number: the link says it is this one, whatever its head, and GitHub unreadable is a refusal
    there too, since a pull request is known to be open."""
    entry = c.entry or {}
    if entry.get("landed"):
        c.answer = dict(entry.get("seen") or {})
        return None
    ref = entry.get("number") or (c.branch if entry.get("pushed") else None)
    if ref is None:
        return None
    answer = sdlc.tracker(c.main, c.cfg).proposal(ref)
    opened = entry.get("number") is not None or entry.get("url")
    if answer["state"] == "unknown" and opened:
        shown = f"#{ref}" if entry.get("number") else entry["url"]
        return (
            f"couldn't read pull request {shown}: {answer['why']}. Nothing was changed; close "
            "again once it can be read"
        )
    if entry.get("number") is None:
        link = entry.get("url")
        ours = answer["url"] == link if link else answer["state"] == "open"
        if answer["state"] == "unknown" or not (ours or answer["head"] == entry["pushed"]):
            return None
        c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    c.answer = answer
    return None


def _landed_on(c: sdlc.closing._Close) -> str | None:
    """The base branch's commit the merged change sits on, or None while this repo doesn't hold
    it: the one before the change's first commit, or before the one commit a wrong merge made."""
    sha = (c.answer or {}).get("sha")
    if not sdlc.closing._held_here(c.main, sha):
        return None
    ours = sdlc._git(c.main, "show", "-s", "--format=%s", sha) == f"Close {c.branch}"
    back = int((c.entry or {}).get("commits") or 1) + 1 if ours else 1
    return sdlc._git(c.main, "rev-parse", "--verify", "-q", f"{sha}~{back}")


def _plans(c: sdlc.closing._Close) -> dict:
    """The deploy and the cleanup this change's landing runs, `{deploy, cleanup}`, each its plan
    or None, from the config on the base branch as it was before the change: where it merged, or,
    until it has, the newest base branch this repo holds."""
    merged = (c.answer or {}).get("state") == "merged"
    held = c.tip if sdlc.closing._held_here(c.main, c.tip) else c.trunk
    return _plans_at(c, (_landed_on(c) if merged else None) or held)


def _plans_at(c: sdlc.closing._Close, ref: str) -> dict:
    """`_plans()` from the config the commit `ref` holds."""
    at = sdlc._config_at(c.main, ref)
    return {
        "deploy": sdlc.closing._deploy_plan(at, c.cfg, _number(c)),
        "cleanup": sdlc.closing._cleanup_plan(at, c.cfg, _number(c)),
    }


def _agreed(c: sdlc.closing._Close, commands: dict) -> bool:
    """Whether a yes named exactly `commands`, and the fixups to fold when there are any: the one
    just given, when the run carries its key, else the one the record keeps, which never covers a
    fold and where none at all is a yes to no command."""
    if c.asked:
        return c.asked == sdlc.closing._commands_key(commands, c.fold)
    return c.fold is None and commands == (
        (c.entry or {}).get("approved") or {"deploy": None, "cleanup": None}
    )


def _approving(c: sdlc.closing._Close, commands: dict) -> dict:
    """What a run that carries a yes adds to the record: `approved`, those `commands`, or nothing
    when the yes was given on others or the run carries none."""
    return {"approved": commands} if c.asked and _agreed(c, commands) else {}


# ------------------------------------------------ what it refuses


def _read_fixups(c: sdlc.closing._Close) -> None:
    """Read the change's branch on the remote into `c.remote_branch`, the one commit the push's
    lease names, and what others put there since close last pushed into `c.fold` or `c.foreign`
    (`_sort_fixups()`). A run fetches it; `--check` fetches it into a folder that goes once it is
    read, with git told to write no ref, no `FETCH_HEAD` and no object here. A fetch that fails is
    said as that: with the commits unread, nothing can say whose they are, so no command to force
    them away goes with it."""
    c.fold, c.foreign = None, []
    c.remote_branch, why = sdlc.closing._remote_tip(c, c.branch)
    sha, ref = c.remote_branch, f"refs/heads/{c.branch}"
    if why or sha is None or sha in _pushed_last(c):
        c.foreign = [why] if why else []
    elif sdlc.closing._held_here(c.main, sha):
        _sort_fixups(c, sha)
    elif not c.check_only:
        made = sdlc.closing._ask_remote(c.main, "fetch", "-q", c.remote, ref)
        c.foreign = _unfetched(c, made)
        if not c.foreign:
            _sort_fixups(c, sha)
    else:
        with tempfile.TemporaryDirectory(prefix="sdlc-close-") as tmp:
            apart = {
                "GIT_OBJECT_DIRECTORY": tmp,
                "GIT_ALTERNATE_OBJECT_DIRECTORIES": str(sdlc.git_common_dir(c.main) / "objects"),
            }
            made = sdlc.closing._ask_remote(
                c.main, "fetch", "-q", "--no-write-fetch-head", "--no-tags", "--refmap=",
                "--no-auto-maintenance", "--no-recurse-submodules", c.remote, ref, env=apart,
            )  # fmt: skip
            c.foreign = _unfetched(c, made)
            if not c.foreign:
                _sort_fixups(c, sha, env=apart)


def _unfetched(c: sdlc.closing._Close, made: subprocess.CompletedProcess) -> list[str]:
    """The refusal for the change's branch when the fetch `made` of it failed, or nothing."""
    if made.returncode == 0:
        return []
    return [f"couldn't fetch {c.branch} from {c.remote}: {made.stderr.strip()}. Nothing there was "
            "changed; close again once it can be read"]  # fmt: skip


def _pushed_last(c: sdlc.closing._Close) -> list[str]:
    """The commits the change's remote branch may be at with nobody else's on it: its `Close`
    commit, and what close last left or took in there, `folded` until the fold is pushed."""
    entry = c.entry or {}
    return [s for s in (entry.get("close"), entry.get("folded") or entry.get("pushed")) if s]


def _sort_fixups(c: sdlc.closing._Close, sha: str, env: dict | None = None) -> None:
    """Sort the commits `sha`, the change's remote branch, holds that close didn't push. Plain ones
    on top of what it last pushed for an open pull request are fixups, `c.fold`: `{tip, start,
    commits, deletes}`, oldest first, each commit `{sha, author, email, subject, paths}`, and the
    main checkout's files they delete between them. Any other is `c.foreign`, today's refusal with
    the reason in front: a rewritten branch, a merge, which would carry other changes' work into
    this one, or a path in the work folder or in its place (`_overlaps()`), read commit by commit,
    so one a later commit takes back still counts."""
    main, rel, why = c.main, sdlc.work_rel(c.main), ""
    start = next((s for s in _pushed_last(c) if sdlc.closing._git_said(
        main, "merge-base", "--is-ancestor", s, sha, env=env) is not None), None)  # fmt: skip
    rows = sdlc.closing._git_said(main, "rev-list", "--reverse", "--topo-order", "--parents",
                     f"{start}..{sha}", env=env) if start else ""  # fmt: skip
    commits: list[dict] = []
    if (c.entry or {}).get("number") is None:
        pass  # nothing is proposed, so there is no pull request to push a fixup to
    elif not rows:
        why = f"Somebody rewrote {c.branch} on {c.remote} since close pushed it. "
    elif merge := next((row[:10] for row in rows.splitlines() if row.count(" ") > 1), None):
        why = f"{merge} is a merge commit, which would put other changes' work into this one. "
    else:
        commits = [_read_commit(main, row.split()[0], env=env) for row in rows.splitlines()]
        for f in commits:
            held = [p for p in f["paths"] or () if _overlaps(p, rel)]
            if f["paths"] is None:
                why = why or f"{f['sha'][:10]} couldn't be read. "
            elif held:
                why = why or (f"{f['sha'][:10]} changes {_one_line(held[0])}, which is in or "
                              f"replaces {rel}/, and close takes nothing there from a pull "
                              "request. ")  # fmt: skip
    if commits and not why:
        gone = sdlc.closing._git_said(main, "diff", "--name-only", "-z", "--diff-filter=D",
                                      "--find-renames", start, sha, env=env) or ""  # fmt: skip
        here = [p for p in gone.split("\0") if p and _holds(main, f"{c.trunk}:{p}")]
        c.fold = {"tip": sha, "start": start, "commits": commits, "deletes": here}
        return
    entry = c.entry or {}
    known = [s for s in (entry.get("folded"), entry.get("pushed"), c.tip)
             if s and _holds(main, f"{s}^{{commit}}", env=env)]  # fmt: skip
    listed = (
        sdlc.closing._git_said(main, "log", "--format=%h %an: %s", sha, "--not", *known, env=env)
        or ""
    )
    c.foreign = [
        f"{why}{c.branch} on {c.remote} holds commits close didn't push, which it never "
        f"overwrites: {'; '.join(listed.splitlines()) or sha}. {_by_hand(c)}"
    ]


def _overlaps(path: str, folder: str) -> bool:
    """Whether a file at `path` is in `folder`, or takes the place of it or of a folder it is in.
    Case is ignored, since a filesystem that ignores it has one folder for every spelling: a
    symlink at `.SDLC` there replaces `.sdlc/` with all it holds, what git ignores included."""
    one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
    return one.startswith(other) or other.startswith(one)


def _holds(main: Path, what: str, env: dict | None = None) -> bool:
    """Whether git finds the object `what` names, under `env`."""
    return sdlc.closing._git_said(main, "cat-file", "-e", what, env=env) is not None


def _read_commit(main: Path, sha: str, env: dict | None = None) -> dict:
    """A commit's `{sha, author, email, subject, paths}`, a rename as both its paths; `paths` is
    None when git can't read it, never an empty list. The words are each one line: git keeps a
    carriage return or a Unicode line break in a name, and one written into the change's message
    would start a line `metrics.parse_trailers()` reads as a trailer of its own."""
    said = sdlc.closing._git_said(main, "log", "-1", "--no-show-signature", "--no-renames",
                                  "--name-only", "-z", "--format=%an%x00%ae%x00%s", sha,
                                  env=env)  # fmt: skip
    author, email, subject, *paths = (said or "\0\0").split("\0")
    # Git puts one newline between what it says of the commit and its first path.
    paths = [p.removeprefix("\n") if i == 0 else p for i, p in enumerate(paths)]
    return {"sha": sha, "author": " ".join(author.split()), "email": "".join(email.split()),
            "subject": " ".join(subject.split()),
            "paths": None if said is None else [p for p in paths if p]}  # fmt: skip


def _one_line(path: str) -> str:
    """`path` as one line shows it: quoted, all but ASCII escaped, when it holds anything that
    doesn't print, so a name can't add lines to a preview and push others past its cut."""
    return path if path.isprintable() else json.dumps(path)


def _by_hand(c: sdlc.closing._Close) -> str:
    """The way on past commits on the change's remote branch that close won't take: the person's,
    down to the forced push."""
    entry = c.entry or {}
    kept = entry.get("folded") or entry.get("pushed") or ""  # none pushed: the branch goes
    back = (f"git push --force-with-lease={c.branch}:{c.remote_branch} {c.remote} "
            f"{kept}:refs/heads/{c.branch}")  # fmt: skip
    return (f"Bring what you want to keep into {c.tree} and ship it again, then take them off "
            f"{c.remote} yourself with `{back}`, and close again")  # fmt: skip


def _named(fold: dict) -> str:
    """Each fixup by author and subject, oldest first."""
    return "; ".join(f"{f['author']}: {f['subject']}" for f in fold["commits"])


def _foreign_commits(c: sdlc.closing._Close) -> list[str]:
    """The refusal for what `_read_fixups()` found on the change's remote branch: commits that
    can't be folded, or, in a run, fixups the yes it carries didn't name."""
    if c.fold and not c.check_only and not _agreed(c, sdlc.closing._commands(c.shown)):
        return [
            f"{c.branch} on {c.remote} holds commits close didn't push: {_named(c.fold)}. Nothing "
            "there was changed: close again, and it asks to fold them into the change's own commit"
        ]
    return c.foreign


def _proposal_refusals(c: sdlc.closing._Close) -> list[str]:
    """Everything that stops the change from being proposed or brought up to date, read before any
    commit or push."""
    found = sdlc.closing._local_ahead(c) + _foreign_commits(c)
    if why := sdlc.closing._no_rebase_merge(c):
        found.append(why)
    return found + _landing_refusals(c)


def _landing_refusals(c: sdlc.closing._Close) -> list[str]:
    """What stops the change from landing either way, a pull request or directly (682), read before
    any commit or push: an issue it wasn't numbered from, another change's open deploy, a branch
    carrying another change, the output checks' gaps, and what its register plan refuses."""
    found: list[str] = []
    mirror = sdlc.tracker(c.main, c.cfg)
    if c.entry is None and hasattr(mirror, "owns"):
        # Its number would close somebody else's issue as the pull request merged.
        change = {"id": _number(c), "name": c.branch, "slug": c.branch.partition("-")[2]}
        if why := mirror.owns(change):
            found.append(f"{c.branch} wasn't numbered from a GitHub issue ({why}): close it with "
                         '[git] land = "local"')  # fmt: skip
    found += sdlc.closing._open_deploys(c)
    if others := sdlc.closing._carries_others(c.main, c.branch, c.trunk):
        found.append(f"{c.branch} carries another change's commits ({', '.join(others)}): put it "
                     "back on its own before proposing it")  # fmt: skip
    found += sdlc.closing._output_refusals(c)
    plan = _pr_register(c, c.tip if sdlc.closing._held_here(c.main, c.tip) else c.trunk)
    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    sdlc.closing._say_renumbered(c.report, plan["renumbered"], False)
    return found + [f"register: {r}" for r in plan["refusals"]]


# ------------------------------------------------ the `Close` commit


def _pr_register(c: sdlc.closing._Close, at: str) -> dict:
    """`register_plan()` for the change on the register commit `at` holds, from the texts close
    kept, through close's own (`_branch_register_plan()`): two proposals can each hold an id the
    other lands first, so one the register gives to another entry takes its day's next free one
    instead of a refusal (`renumbered`), as a local close does."""
    kept = (sdlc.closing._kept(c, "intent.md"), sdlc.closing._kept(c, sdlc.ENTRIES))
    return sdlc.closing._branch_register_plan(c.main, c.branch, at, kept)


def _pr_tree(main: Path, commit: str, folder: str, files: dict[str, str]) -> tuple[str, str | None]:
    """(the tree of `commit` without `folder` and with each of `files`, a path's text, why not):
    built in an index of its own, so no checkout and no other session's index is touched."""
    with tempfile.TemporaryDirectory(prefix="sdlc-close-") as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        listed = sdlc.closing._git_bytes(
            main, "ls-tree", "-r", "-z", "--name-only", commit, "--", folder
        )
        steps: list[tuple[list[str], bytes | None]] = [(["read-tree", commit], None)]
        steps.append((["update-index", "--force-remove", "-z", "--stdin"], listed.stdout))
        made = listed
        for path, text in files.items():
            if not made.returncode:
                made = sdlc.closing._git_bytes(
                    main, "hash-object", "-w", "--stdin", data=text.encode("utf-8")
                )
            blob = f"100644,{made.stdout.decode('utf-8', 'replace').strip()},{path}"
            steps.append((["update-index", "--add", "--cacheinfo", blob], None))
        steps.append((["write-tree"], None))
        for args, data in steps:
            made = (
                sdlc.closing._git_bytes(main, *args, data=data, env=env)
                if not made.returncode
                else made
            )
        if made.returncode:
            said = made.stderr.decode("utf-8", "replace")
            return "", f"building its `Close` commit's files failed: {said.strip()}"
        return made.stdout.decode("utf-8").strip(), None


def _kept_trailers(main: Path, close: str) -> list[str]:
    """An earlier `Close` commit's measured trailers, as it says them: every one of them but
    `REMADE`."""
    lines = (sdlc._git(main, "show", "-s", "--format=%B", close) or "").splitlines()
    return [
        line for line in lines
        if line.startswith("Sdlc-") and line.partition(":")[0] not in sdlc.closing.REMADE
    ]  # fmt: skip


def _pr_commit(
    c: sdlc.closing._Close, commit: str, again: bool, way: str = "pr"
) -> tuple[dict, str | None]:
    """(the record's `{commit, commits, base, close}` for the change at `commit` on `c.tip`, why
    not). Its `Close` commit is made on `commit` with the message, the register edits and the
    trailers a local close writes, and a last trailer saying how many commits to count back past.
    For a direct landing (682, `way` `direct`), its message closes the change's issues, as the push
    of a local close's does, and its last trailer says `way=direct`, with nothing to count: it sits
    right on its `Sdlc-Base:`.
    With `again`, only the base moved: the numbers and the author date stay the first `Close`'s, the
    day the change was proposed. One a stopped run already made for the same two commits is used."""
    main, branch, entry = c.main, c.branch, c.entry or {}
    count = sdlc._git(main, "rev-list", "--count", f"{c.tip}..{commit}") or "0"
    made = {"commit": commit, "commits": int(count), "base": c.tip}
    if all(entry.get(k) == v for k, v in made.items()) and sdlc.closing._held_here(
        main, entry.get("close")
    ):
        sdlc.closing.unknown_fixes(c, entry["close"])
        return {**made, "close": entry["close"]}, None
    folder = f"{sdlc.work_rel(main)}/{branch}"
    plan = _pr_register(c, commit)
    if plan["refusals"]:
        return {}, "; ".join(plan["refusals"])
    c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
    sdlc.closing._say_renumbered(c.report, plan["renumbered"], False)
    files = sdlc.register_of(main).files(plan)
    tree, why = _pr_tree(main, commit, folder, files)
    if why:
        return {}, why
    if again:
        c.captured[:] = _kept_trailers(main, entry["close"])
    else:
        sdlc.closing._step_measure(c)
    intent = sdlc.closing._kept(c, "intent.md")
    c.report.pop("fixes_unknown", None)  # the commit made here says it afresh (792 R13)
    fixes = sdlc.closing.fix_trailers(main, branch, intent, c.report)
    if fixes:
        c.report["fixes"] = fixes
    via = f"way=pr commits={count}" if way == "pr" else f"way={way}"
    trailers = [*c.captured, f"{sdlc.BASE_KEY}: {c.tip}", *fixes,
                *sdlc.closing.origin_trailer(main, branch, intent),
                f"{sdlc.closing.LANDED_VIA}: {via}"]  # fmt: skip
    # Never a sha: GitHub gives every commit it rebases a new one.
    said = "Its artifacts are in the commit before it."
    # Only where the commit holds the register: on issues the finish gives the id (739 R11).
    for old, new in plan["renumbered"].items() if files else ():
        said += f"\nFiled {old} as {new}: the register had given {old} to another entry."
    closes = _closing_lines(c, intent or "") if way == "direct" else None
    message = sdlc.closing._close_message(branch, said, closes, trailers)
    args = ["commit-tree", tree, "-p", commit, *message]
    if again:
        proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
        dated = {"GIT_AUTHOR_DATE": proposed}
        done = sdlc.closing._git_bytes(main, *args, env=dated)
    else:
        done = sdlc.closing._git_bytes(main, *args)
    if done.returncode:
        return {}, f"git commit-tree failed: {done.stderr.decode('utf-8', 'replace').strip()}"
    return {**made, "close": done.stdout.decode("utf-8").strip()}, None


def _same_change(main: Path, old: tuple[str, str], new: tuple[str, str]) -> bool:
    """Whether two `(base, tip)` spans hold the same change: the same commits, by author, date and
    message, with the same lines added and removed. A rebase onto a moved base keeps all of that;
    shipping again changes some of it. Read from the commits, so a close that stopped between its
    rebase and its record still knows. A span that can't be read is another change, never this."""

    def told(span: tuple[str, str]) -> str | None:
        log = sdlc._git(
            main, "log", "--reverse", "--no-color", "--no-ext-diff", "--no-textconv",
            "--no-renames", "--binary", "--full-index", "-p", "-U0",
            "--format=%an%n%ae%n%aI%n%B", "..".join(span),
        )  # fmt: skip
        # Where a hunk sits and which blob it came from move with the base; what it says doesn't.
        return log and re.sub(r"^(?:@@ .*|index [0-9a-f]+\.\.[0-9a-f]+.*)$", "", log, flags=re.M)

    first = told(old)
    return first is not None and first != "" and first == told(new)


def _shipped_again(c: sdlc.closing._Close) -> bool:
    """Whether the change's branch holds another change than the one proposed: it was shipped
    again since, or was never proposed."""
    entry = c.entry or {}
    if not entry.get("commit"):
        return True
    tip = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
    if tip == entry["commit"]:
        return False
    if not sdlc.closing._held_here(c.main, entry["commit"], entry["base"]):
        return True
    since = (
        sdlc._git(c.main, "merge-base", tip, c.tip)
        if sdlc.closing._held_here(c.main, c.tip)
        else None
    )
    since = since or sdlc._git(c.main, "merge-base", tip, c.trunk) or ""
    return not _same_change(c.main, (entry["base"], entry["commit"]), (since, tip))


# ------------------------------------------------ a teammate's fixups

# Who is never credited: nothing public names an agent. An address, or a mark any of them carries.
AGENT_EMAILS = ("noreply@anthropic.com", "cursoragent@cursor.com")
AGENT_MARK = "[bot]"
CREDIT_RE = re.compile(r"^co-authored-by:.*<([^<>]*)>\s*$", re.I | re.M)
TRAILER_LINE_RE = re.compile(r"[A-Za-z0-9-]+:\s|\s+\S")


def _an_agent(name: str, email: str) -> bool:
    """Whether a commit's author is an agent, by address or mark: a person may share its name."""
    return email.lower() in AGENT_EMAILS or AGENT_MARK in f"{name} {email}".lower()


def _credited(message: str, own: str, authors: list[tuple[str, str]]) -> str:
    """The change's `message` with a `Co-authored-by:` line for each of `authors`, `(name, email)`,
    in its trailer block when it ends in one, else in a new last paragraph. Each address is credited
    once, whatever its case, and never an agent, `own` (the change's author) or one the message
    credits already; with nobody to add, the message as it is. Pure."""
    held = {own.lower(), *(m.group(1).lower() for m in CREDIT_RE.finditer(message))}
    lines = []
    for name, email in authors:
        if email.lower() not in held and not _an_agent(name, email):
            held.add(email.lower())
            lines.append(f"Co-authored-by: {name} <{email}>")
    if not lines:
        return message
    body = message.rstrip("\n")
    _, many, last = body.rpartition("\n\n")  # a lone paragraph is the subject, never trailers
    block = many and all(TRAILER_LINE_RE.match(line) for line in last.splitlines())
    return body + ("\n" if block else "\n\n") + "\n".join(lines) + "\n"


def _folded(c: sdlc.closing._Close, commit: str) -> tuple[str, str | None]:
    """(the change's commit with the fixups of `c.fold` in it, why not): `commit`, the change's
    newest on the base branch, made again with their files, its own author, date and message and
    their credit lines, and its branch moved to it in its worktree by a reset git refuses when work
    there would be lost. The files are git's merge of the two since the `start` they sit on, whose
    tree lacks the change's folder, so that and the register stay the change's own. A fold already
    in `commit`, which a stopped run leaves, keeps it."""
    main, fold = c.main, c.fold
    made = sdlc.closing._git_bytes(main, "merge-tree", "--write-tree", "--name-only",
                                   "--no-messages", "-z", f"--merge-base={fold['start']}", commit,
                                   fold["tip"])  # fmt: skip
    tree, *both = [p for p in made.stdout.decode("utf-8", "replace").split("\0") if p] or [""]
    if made.returncode:
        said = made.stderr.decode("utf-8", "replace").strip()
        what = f"conflicts in {', '.join(both)}" if both else f"failed: {said}"
        return "", (f"folding what others pushed to {c.branch} {what}, so nothing was pushed. "
                    f"{_by_hand(c)}")  # fmt: skip
    said = sdlc.closing._git_said(main, "show", "-s", "--no-show-signature",
                     "--format=%an%x00%ae%x00%aI%x00%B", commit)  # fmt: skip
    if said is None:
        return "", f"{commit} couldn't be read, so nothing was folded into it"
    name, email, dated, message = said.split("\0", 3)
    message = message.rstrip("\n") + "\n"
    credited = _credited(message, email, [(f["author"], f["email"]) for f in fold["commits"]])
    new = commit
    if (tree, credited) != (sdlc._git(main, "rev-parse", f"{commit}^{{tree}}"), message):
        authored = {"GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email,
                    "GIT_AUTHOR_DATE": dated}  # fmt: skip
        done = sdlc.closing._git_bytes(main, "commit-tree", tree, "-p", f"{commit}^", "-F", "-",
                          data=credited.encode("utf-8"), env=authored)  # fmt: skip
        if done.returncode:
            said = done.stderr.decode("utf-8", "replace").strip()
            return "", f"folding what others pushed failed: git commit-tree: {said}"
        new = done.stdout.decode("utf-8").strip()
        if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", new):
            return "", f"{c.branch} couldn't be moved to its commit with the fixups: {err}"
    c.report["folded"] = [
        {"sha": f["sha"], "author": f["author"], "subject": f["subject"],
         "credited": not _an_agent(f["author"], f["email"])} for f in fold["commits"]
    ]  # fmt: skip
    c.report["done"].append("fold")
    return new, None


# ------------------------------------------------ the pull request's text


def _pr_text(c: sdlc.closing._Close) -> tuple[str, str]:
    """The pull request's (title, body), from the change's own commit: the issues it closes first,
    where no unclosed fence or comment below can hide them, then the intent, then what ship's
    review found, both with their closing keywords defused by the tracker. Cut by line at GitHub's
    limit, naming the folder that holds the rest."""
    main, branch = c.main, c.branch
    folder = f"{sdlc.work_rel(main)}/{branch}"
    text = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
    intent = sdlc._body_of(text).strip()
    heading = next((ln[2:] for ln in intent.splitlines() if ln.startswith("# ")), branch)
    title = sdlc.TITLE_ID_RE.sub("", heading.strip()) or branch
    closes = _closing_lines(c, text)
    mirror = sdlc.tracker(main, c.cfg)
    # Without the heading, which is the title, and the template's note under it on the file itself.
    intent = re.sub(rf"\A# {re.escape(heading)}\n+(?:>.*\n)*\n*", "", intent)
    found = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.FINDINGS}")
    entries = sdlc._findings_from_text(found)[0] if found else []
    listed = [f"- {e['id']} ({e['rank']}, {e['pass']}): {e['title']} — {e['disposition']}"
              for e in entries]  # fmt: skip
    review = "\n".join(listed) or "No findings recorded."
    prose = f"{intent}\n\n## Review\n\n{review}\n"
    # Theirs to write, never to close an issue by: only the lines on top do that (532).
    prose = mirror.defused(prose) if hasattr(mirror, "defused") else prose
    return title, sdlc.closing._fitted(f"{closes}\n\n{prose}".lstrip(), folder)


def _closing_lines(c: sdlc.closing._Close, text: str) -> str:
    """The tracker's lines closing the change's own issue and those its intent's `closes:` line
    names, from the intent's `text`: "" where the tracker has none."""
    issues = [int(_number(c)), *(int(n) for n in sdlc.frontmatter_list(text, "closes") or []
                                 if n.isdigit())]  # fmt: skip
    mirror = sdlc.tracker(c.main, c.cfg)
    return mirror.closing(list(dict.fromkeys(issues))) if hasattr(mirror, "closing") else ""


# ------------------------------------------------ proposing, and bringing one up to date


def _rebased(c: sdlc.closing._Close) -> tuple[str, str | None]:
    """(the change's commit on top of the base branch, why not): rebased in its own worktree when
    the base has moved, as `cmd_base()` does it, and put back when it conflicts or when nothing of
    it is left to propose."""
    before = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
    if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, before) is not None:
        return before, None
    if err := sdlc._git_err(c.tree, "rebase", "-q", c.tip):
        both = (sdlc._git(c.tree, "diff", "--name-only", "--diff-filter=U") or "").splitlines()
        sdlc._git_err(c.tree, "rebase", "--abort")
        if c.entry:
            sdlc.closing._save(c, seen={**(c.entry.get("seen") or {}), "problem": "conflict"})
        return "", (
            f"rebasing {c.branch} onto {c.trunk} conflicts{' in ' if both else ''}"
            f"{', '.join(both)}, so it was aborted and nothing was pushed: {err}. Run /sdlc:ship "
            f"{_number(c)} to resolve it, then /sdlc:close {_number(c)} again"
        )
    after = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
    if sdlc._git(c.main, "rev-list", "--count", f"{c.tip}..{after}") in (None, "0"):
        sdlc._git_err(c.tree, "reset", "--keep", before)
        return "", (
            f"every change {c.branch} makes is on {c.trunk} already, so there is nothing to "
            "propose; its branch was put back"
        )
    return after, None


def _propose(c: sdlc.closing._Close) -> int:
    """Push the change with its `Close` commit and open its pull request, or, when the base moved,
    it was shipped again or others pushed to its branch, bring both up to date: the base branch
    fast-forwarded, the change rebased onto it, their fixups folded in (`_folded()`), a new `Close`
    made, the branch pushed with its lease, then GitHub told. The record is written before the push
    and after each step past it, so a rerun picks up from any stop; the lock is held for the writes
    here, never across the push."""
    main, report = c.main, c.report
    if refusals := _proposal_refusals(c):
        return sdlc.closing._refuse(c, *refusals)
    again = not _shipped_again(c)
    before = sdlc._git(main, "rev-parse", c.trunk)
    if err := sdlc.closing._move_base(c):
        return sdlc.closing._refuse(
            c, f"{c.trunk} couldn't be fast-forwarded to {c.remote}'s: {err}"
        )
    if c.own_repo and sdlc.closing._merged_scripts(main, before, c.trunk):
        return sdlc.closing._handoff(main, sdlc.closing._same_run(c), "merged", report)
    with sdlc.closing._main_lock(main):
        if err := _make_proposal(c, again):
            return sdlc.closing._refuse(c, err)
    entry = c.entry
    if c.remote_branch != entry["close"]:
        err = sdlc.closing._push_change(
            main, c.remote, c.branch, entry["close"], c.remote_branch, c.trunk
        )  # fmt: skip
        if err:
            _read_fixups(c)
            arrived = _foreign_commits(c)
            return sdlc.closing._refuse(c, f"pushing {c.branch} failed: {err}. Nothing is lost: "
                                        "close again once the cause is fixed",
                                        *arrived)  # fmt: skip
        report["done"].append("push branch")
    c.entry = {k: v for k, v in entry.items() if k != "folded"}  # its fixups are in what is there
    if err := sdlc.closing._save(c, pushed=entry["close"]):
        return sdlc.closing._refuse(c, err)
    return _tell_github(c)


def _make_proposal(c: sdlc.closing._Close, again: bool) -> str | None:
    """The change's commit on the base branch, its `Close` commit and the record of both, under
    `_main_lock()`: why not, or None."""
    # Read again under the lock: another close may have landed one since the refusals did.
    if held := sdlc.closing._open_deploys(c):
        return "; ".join(held)
    old = (c.entry or {}).get("commit")
    before = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
    commit, why = _rebased(c)
    if c.fold and not why:
        commit, why = _folded(c, commit)
        if why:
            sdlc._git_err(c.tree, "reset", "-q", "--keep", before)
    if why:
        return why
    if err := sdlc.closing._step_verify(c):
        return err
    sdlc._git(c.main, "update-ref", sdlc.BASE_REF + c.branch, c.tip)
    made, why = _pr_commit(c, commit, again)
    if why:
        return f"its Close commit wasn't made: {why}"
    if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
        return f"its Close commit couldn't be kept: {err}"
    told = (c.entry or {}).get("told")
    seen = {k: v for k, v in ((c.entry or {}).get("seen") or {}).items() if k != "problem"}
    c.report["done"].append("commit")
    # Recorded only once the branch holds them: a stop before this leaves the fixups to be asked
    # about again, where a record ahead of the branch would have the next push drop them.
    folded = {"folded": c.fold["tip"]} if c.fold else {}
    _keep_unknown(c)
    # The text the pull request shows is still this change's when only its base moved.
    return sdlc.closing._save(c, **made, **folded,
                              **_approving(c, sdlc.closing._commands(c.shown)), seen=seen,
                              told=commit if again and told == old else told)  # fmt: skip


def _keep_unknown(c: sdlc.closing._Close) -> None:
    """The fixed bugs this run's `Close` commit records as unknown, `{ids, why}`, set on the
    change's entry for the `_save()` that records the commit, or taken off it when it records
    none, so every later run names what the commit says (792 R13)."""
    entry = {k: v for k, v in (c.entry or {}).items() if k != "fixes_unknown"}
    if unknown := c.report.get("fixes_unknown"):
        entry["fixes_unknown"] = unknown
    c.entry = entry


def _tell_github(c: sdlc.closing._Close) -> int:
    """Open or update the pull request for the branch just pushed, and record it: exit 0 once it is
    proposed, auto-merge or not."""
    entry, report = c.entry, c.report
    title, body = _pr_text(c)
    fresh = entry.get("told") != entry["commit"]
    said = sdlc.tracker(c.main, c.cfg).propose({
        "branch": c.branch, "base": c.trunk, "sha": entry["close"],
        "title": title if fresh else None, "body": body if fresh else None,
    })  # fmt: skip
    if said["error"]:
        return sdlc.closing._refuse(c, f"{c.branch} is pushed, but its pull request isn't up to "
                                    f"date: {said['error']}. Nothing is lost: close "
                                    "again")  # fmt: skip
    seen = {"state": "open", "head": entry["close"], "sha": None, "url": said["url"],
            "number": said["number"], "auto_merge": said["auto_merge"],
            "why": said["why"]}  # fmt: skip
    err = sdlc.closing._save(
        c,
        number=said["number"],
        url=said["url"],
        told=entry["commit"],
        seen=sdlc.closing._seen(seen),
    )
    if err:
        return sdlc.closing._refuse(c, err)
    report["done"].append("pull request")
    report.update(state="proposed", pr={**report.get("pr", {}), **{
        k: said[k] for k in ("number", "url", "auto_merge", "why")}})  # fmt: skip
    _say_next(c)
    return sdlc.closing._emit(report, 0)


def _say_next(c: sdlc.closing._Close) -> None:
    """What moves a proposed change on, in the report: GitHub by itself, or the person."""
    number = _number(c)
    if c.report["pr"].get("auto_merge"):
        c.report["next"] = f"GitHub merges it once the repo's rules pass; then /sdlc:close {number}"
    else:
        c.report["next"] = (f"auto-merge is off: once it is approved and its checks pass, "
                            f"{sdlc.BY_HAND_MERGE}, then /sdlc:close {number}")  # fmt: skip


def _wait(c: sdlc.closing._Close) -> int:
    """Say how the pull request stands, turning auto-merge on when it is off: never a failed close,
    since nothing here waits on close."""
    if why := _foreign_commits(c):
        return sdlc.closing._refuse(c, *why)
    answer = dict(c.answer)
    if not answer["auto_merge"]:
        said = sdlc.tracker(c.main, c.cfg).propose({
            "branch": c.branch, "base": c.trunk, "sha": c.entry["close"], "title": None,
            "body": None,
        })  # fmt: skip
        answer.update(auto_merge=said["auto_merge"], why=said["error"] or said["why"])
        c.report["pr"].update(auto_merge=answer["auto_merge"], why=answer["why"])
    if err := sdlc.closing._save(
        c, seen=sdlc.closing._seen(answer), **_approving(c, sdlc.closing._commands(c.shown))
    ):
        return sdlc.closing._refuse(c, err)
    _say_next(c)
    return sdlc.closing._emit(c.report, 0)


def _say_closed(c: sdlc.closing._Close) -> int:
    """A pull request closed unmerged is the person's call: the two ways on, and nothing done."""
    if not c.check_only and (err := sdlc.closing._save(c, seen=sdlc.closing._seen(c.answer))):
        return sdlc.closing._refuse(c, err)
    number, pr = _number(c), c.answer["number"]
    c.report["next"] = (
        f"#{pr} was closed without merging: /sdlc:drop {number} ends the change, or reopen #{pr} "
        f"on GitHub and /sdlc:close {number} again"
    )
    return sdlc.closing._emit(c.report, 0)


# ------------------------------------------------ once it has merged


def _merged_shape(c: sdlc.closing._Close, trees: bool = True) -> str | None:
    """What is wrong with how the change merged, or None: the base branch's own line must hold the
    change's commits and then its `Close`, each with one parent, the pull request's head must be
    the commit close pushed, and each merged commit's files the ones it proposed. Only then do
    release, the retrospective and the metrics find it. `trees` False leaves the files out, since
    working them out writes to git's object store."""
    main, entry, sha = c.main, c.entry, c.answer.get("sha")
    pr, count = f"#{entry['number']}", int(entry["commits"])
    if not sdlc.closing._held_here(main, sha):
        return f"GitHub says {pr} merged as {sha}, which {c.remote}'s {c.trunk} doesn't hold"
    subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
    rows = [row.split() for row in (sdlc._git(
        main, "rev-list", "--first-parent", "--parents", "-n", str(count + 1), sha
    ) or "").splitlines()]  # fmt: skip
    if len(rows[0]) > 2:
        return f"{pr} was merged with a merge commit ({sha[:10]} {subject!r})"
    if subject != f"Close {c.branch}":
        return f"{pr} was squashed into one commit ({sha[:10]} {subject!r})"
    if len(rows) != count + 1 or any(len(row) != 2 for row in rows):
        return f"{pr} merged without {c.branch}'s {count} commit(s) right before its Close"
    if c.answer["head"] != entry["pushed"]:
        return (f"{pr} merged with {c.answer['head'][:10]} as its head, not "
                f"{entry['pushed'][:10]}, the commit close pushed")  # fmt: skip
    if sha not in (sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{c.tip}") or ""):
        return f"{sha[:10]} isn't on {c.trunk}'s own line"
    ours = sdlc._git(main, "rev-list", "--reverse", f"{entry['base']}..{entry['close']}") or ""
    for mine, row in zip(ours.split(), reversed(rows), strict=True) if trees else ():
        tree, why = sdlc.closing._replayed(main, mine, entry["base"], rows[-1][1])
        if why:
            return why
        if tree != sdlc._git(main, "rev-parse", f"{row[0]}^{{tree}}"):
            return f"{row[0][:10]} on {c.trunk} doesn't hold the files {mine[:10]} proposed"
    return None


def _unmerged(c: sdlc.closing._Close) -> list[str]:
    """The refusal for work on the change's branch that its pull request merged without, listed
    with the way on: it was shipped again, and GitHub merged the earlier head before close pushed
    the rest. Finishing would move or remove the branch, and those commits with it. Read against
    the commit close last pushed, since that is what merged; the same change on another base, which
    a stopped refresh leaves, loses nothing."""
    main, pushed, pr = c.main, c.entry["pushed"], f"#{c.entry['number']}"
    tip = sdlc._git(main, "rev-parse", f"refs/heads/{c.branch}") or ""
    ours = f"{pushed}^"
    for held in (ours, c.trunk, *([c.tip] if sdlc.closing._held_here(main, c.tip) else [])):
        if sdlc._git(main, "merge-base", "--is-ancestor", tip, held) is not None:
            return []
    body = sdlc._git(main, "show", "-s", "--format=%B", pushed)
    said = (sdlc.metrics.parse_trailers(body) or {}).get("base")
    now = c.tip if sdlc.closing._held_here(main, c.tip) else c.trunk
    since = sdlc._git(main, "merge-base", tip, now) or ""
    if said and _same_change(main, (said, ours), (since, tip)):
        return []
    listed = sdlc._git(main, "log", "--format=%h %s", "--cherry-pick", "--right-only",
                       f"{ours}...{tip}", "--not", now) or tip  # fmt: skip
    back = sdlc._git(main, "rev-parse", ours) or ours
    return [
        f"{pr} merged without work {c.branch} holds, which finishing would remove: "
        f"{'; '.join(listed.splitlines())}. Keep it on a branch of its own (`git -C {c.tree} "
        f"branch <name>`), put the change back to what merged with `git -C {c.tree} reset --keep "
        f"{back}`, and close again; then open a change for it and `git cherry-pick` those commits "
        "there"
    ]


UNCOUNTED = "so release, the retrospective and the metrics won't count the change"


def _finish(c: sdlc.closing._Close) -> int:
    """Tidy up a change GitHub has merged: check that nothing on its branch stayed behind and the
    shape it merged in, bring the base branch here to the remote's, put the change's branch on its
    merged commit, then mirror it, open its deploy, and remove its worktree and branch as a local
    close does. It commits nothing, pushes nothing and forces nothing, runs only the deploy and
    the cleanup a yes named, and a rerun picks up where a stop left it."""
    refusals = sdlc.closing._local_ahead(c) + (
        [] if c.entry.get("landed") else sdlc.closing._open_deploys(c)
    )
    if refusals := refusals + _unmerged(c):
        return sdlc.closing._refuse(c, *refusals)
    if not c.tidy and (why := _merged_shape(c)):
        sdlc.closing._save(c, seen=sdlc.closing._seen(c.answer, problem="shape"))
        return sdlc.closing._refuse(
            c, f"{why}, {UNCOUNTED}. Nothing here was changed. `sdlc.py close {_number(c)} "
               "--unrecorded` archives it and removes its worktree and branch, and says so on "
               "nothing else",
        )  # fmt: skip
    now = _plans(c)
    ran = sdlc.closing._commands(now)
    if not _agreed(c, ran):
        named = " and ".join(v for v in ran.values() if v) or "none"
        return sdlc.closing._refuse(
            c,
            f"{c.trunk} came with another deploy or cleanup than the last yes named (now {named}): "
            "close again, and it asks with the new one",
        )
    if (more := _approving(c, ran)) and (err := sdlc.closing._save(c, **more)):
        return sdlc.closing._refuse(c, err)
    c.deploy, c.wipe = now["deploy"], now["cleanup"]
    c.report.update({k: v for k, v in now.items() if v})
    c.plan = {"on": False, "remote": c.remote, "branch": c.trunk,
              "off_because": "GitHub has it already"}  # fmt: skip
    c.report["push"] = c.plan
    c.start = sdlc.BASE_REF + c.branch
    c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
    try:
        return sdlc.closing._run_close_steps(c, _finish_steps(c))
    finally:
        sdlc.closing._let_deploy_go(c)


def _finish_steps(c: sdlc.closing._Close) -> list[tuple[str, object]]:
    # The register on GitHub issues is written once GitHub has merged (558 R11); a file register
    # was in the `Close` commit.
    register = (
        [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
    )
    return [
        ("merge", _step_take_base),
        ("verify", _step_unrecorded if c.tidy else _step_shape),
        *register,
        ("archive", sdlc.closing._step_archive),
        ("record landing", _step_record_landing),
        ("remove worktree", sdlc.closing._step_remove_worktree),
        ("delete branch", sdlc.closing._step_delete_branch),
    ]


def _step_take_base(c: sdlc.closing._Close) -> str | None:
    if not c.entry.get("landed") and (held := sdlc.closing._open_deploys(c)):
        return "; ".join(held)
    return sdlc.closing._move_base(c)


def _step_shape(c: sdlc.closing._Close) -> str | None:
    # Read again right before the branch moves: a session may have committed there since.
    if left := _unmerged(c):
        return left[0]
    # The branch goes to the commits that landed, whose folder is the same: `branch -d` then finds
    # it on the base branch, and nothing is forced.
    commit = f"{c.answer['sha']}^"
    if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", commit):
        return f"{c.branch} couldn't be moved to its merged commit: {err}"
    sdlc._git(c.main, "update-ref", c.start, _landed_on(c) or c.tip)
    c.sha = sdlc._git(c.main, "rev-parse", "--short", commit) or "?"
    return sdlc.closing._step_verify(c)


def _step_unrecorded(c: sdlc.closing._Close) -> str | None:
    entry, sha = c.entry, c.answer.get("sha")
    # Before the checks: a commit made while they run is one they may not have seen.
    c.verified = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    if left := _unmerged(c):
        return left[0]
    if _merged_shape(c) is None:
        return f"it merged as it was proposed, so nothing is lost: /sdlc:close {_number(c)} alone"
    parent = _landed_on(c)
    if parent is None:
        return f"{sha} isn't here to compare with what was proposed"
    tree, why = sdlc.closing._replayed(c.main, entry["close"], entry["base"], parent)
    if why:
        return why
    if tree != sdlc._git(c.main, "rev-parse", f"{sha}^{{tree}}"):
        return (
            f"what merged isn't what close proposed: read `git diff {entry['pushed'][:10]} "
            f"{sha[:10]}`, keep what you need, then remove {c.tree} and {c.branch} by hand"
        )
    c.report["unrecorded"] = f"its commits aren't on {c.trunk}'s line, {UNCOUNTED}"
    return None


def _step_record_landing(c: sdlc.closing._Close) -> str | None:
    # In the lock's one hold, the deploy first: a rerun that finds `landed` never writes it again,
    # and one that finds only the deploy's entry leaves that as it is (448 R8).
    if c.entry.get("landed"):
        return None
    if c.deploy and c.branch not in sdlc.deploy_record(c.main):
        sdlc.closing._note_deploying(c)
    if c.entry.get("direct"):
        return sdlc.closing._save(c, landed=c.entry["direct"])
    return sdlc.closing._save(c, landed=c.answer["sha"], seen=sdlc.closing._seen(c.answer))


def _landed_drop(c: sdlc.closing._Close) -> str:
    """The refusal for a dropped change whose pull request merged, with the command that undoes the
    drop: back to the parent of the commit that recorded it, the first one when a second /sdlc:drop
    reworded it, never to the commit proposed. The branch then holds everything shipped, and
    `_unmerged()` compares that with what merged. A commit made since the drop would go with it, so
    each that isn't the change's folder alone is listed, to be kept first."""
    main, branch = c.main, c.branch
    folder = f"{sdlc.work_rel(main)}/{branch}"
    intent = f"{folder}/intent.md"
    drop = None
    for sha in (sdlc._git(main, "log", "--format=%H", branch, "--", intent) or "").splitlines():
        text = sdlc._git(main, "show", f"{sha}:{intent}") or ""
        if sdlc.frontmatter_list(text, "stage") != ["dropped"]:
            break
        drop = sha
    landed = f"its pull request merged, so {branch} landed and isn't a drop: "
    again = f"then /sdlc:close {_number(c)}"
    if drop is None:
        return (
            f"{landed}the drop was never committed, so undo the edit to {intent} in {c.tree}, "
            f"{again}"
        )
    undo = f"`git -C {c.tree} reset --keep {sdlc._git(main, 'rev-parse', f'{drop}^')}`, {again}"
    since = sdlc._git(
        main, "log", "--format=%h %s", f"{drop}..{branch}", "--", ".", f":(exclude){folder}"
    )
    if not since:
        return f"{landed}undo it with {undo}"
    return (
        f"{landed}undoing it takes the commits made since: {'; '.join(since.splitlines())}. Keep "
        f"them on a branch of their own first (`git -C {c.tree} branch <name>`), then undo it with "
        f"{undo}"
    )


def _close_dropped(c: sdlc.closing._Close) -> int:
    """Close a dropped change that has a pull request, or that lands nothing on the base branch
    (`c.apart`): withdraw the one open, with the drop's reason, then record the drop, in a commit as
    `_close_here()` does or on its issue alone (`_close_apart()`). A merged one landed, so it is no
    drop."""
    if c.apart and (why := _no_issue(c)):
        return sdlc.closing._refuse(c, why)
    if (c.entry or {}).get("direct"):
        return sdlc.closing._refuse(c, f"{c.branch} is landing directly on {c.cfg['git']['base']}, "
                                    f"so it isn't a drop: /sdlc:close {_number(c)} finishes "
                                    "it")  # fmt: skip
    unread = None if c.unavailable else _read_proposal(c)  # said below, with the rest
    entry = c.entry or {}
    said = (c.answer or {}).get("state") or ("unknown" if unread else None)
    if c.unavailable or said == "unknown":
        why = c.unavailable or "GitHub couldn't be read"
        return sdlc.closing._refuse(
            c, f"{c.branch}'s pull request can't be withdrawn: {why}. Close again"
        )
    if said == "merged":
        return sdlc.closing._refuse(c, _landed_drop(c))
    c.state = said
    c.report["state"] = sdlc.run_records.proposal_state(entry, said, False)
    if c.check_only:
        c.report.update(asks=True, question=_question(c, "drop"))
    elif said != "closed" and _droppable(c):
        text = (c.folder / "intent.md").read_text(encoding="utf-8")
        reason = sdlc.first_paragraph(sdlc._body_of(text), sdlc.DROPPED)
        gone = sdlc.tracker(c.main, c.cfg).propose({
            "branch": c.branch, "base": c.trunk, "title": None, "body": None,
            "sha": entry.get("close"), "withdraw": f"{c.branch} was dropped: {reason}",
        })  # fmt: skip
        if gone["error"]:
            return sdlc.closing._refuse(
                c, f"its pull request wasn't withdrawn: {gone['error']}. Close again"
            )
        # None open to withdraw, where one was just read: it was closed, or it merged, since.
        if gone["number"] is None and said is not None:
            if why := _read_proposal(c):
                return sdlc.closing._refuse(c, why)
            if c.answer["state"] == "merged":
                return sdlc.closing._refuse(c, _landed_drop(c))
        # With none recorded here, one opened from the branch elsewhere goes too.
        if entry or gone["number"] is not None:
            c.report["done"].append("withdraw pull request")
    c.report["refusals"] = []  # the drop's own way finds every one again
    return _close_apart(c) if c.apart else sdlc.closing._close_here(c)


# ------------------------------------------------ a drop recorded on its issue alone


def _no_issue(c: sdlc.closing._Close) -> str | None:
    """Why the drop can't be recorded, or None: its issue is the only record there will be."""
    if c.unavailable is None and sdlc.ids_mode(c.main, c.cfg) == "github":
        return None
    return (
        f'with [git] land = "pr" a drop is recorded on the change\'s own GitHub issue alone, and '
        f"{c.branch}'s can't be written from here: "
        f"{c.unavailable or 'archive.target is ' + repr(c.cfg['archive']['target'])}. Nothing was "
        "removed; close again once it can be"
    )


def _droppable(c: sdlc.closing._Close) -> bool:
    """Whether nothing refuses the drop, each reason added to the report: what every close refuses,
    and, for one with no commit to make, a branch the base branch already holds."""
    if sdlc.closing._checkout_refusals(c):
        return False
    if c.apart and sdlc._git(c.main, "merge-base", "--is-ancestor", c.branch, c.trunk) is not None:
        c.report["refusals"].append(
            f"{c.branch} is already on {c.trunk}: it landed, so it isn't a drop"
        )
    return not c.report["refusals"]


def _close_apart(c: sdlc.closing._Close) -> int:
    """Close a dropped change with no commit and no push: archive it to its issue, which has to read
    back, keep its last commit under `sdlc.KEPT_REF`, then remove its worktree and its branch, and
    run the cleanup the question named. Nothing is measured, since those numbers live on a `Drop`
    commit, and commits only the local base branch has don't matter, since it never moves. A rerun
    goes on from the step that stopped: the archive reuses what its issue holds, and the ref is
    written again to the same commit."""
    if not _droppable(c):
        return sdlc.closing._emit(c.report, 1)
    main, branch, report, remote = c.main, c.branch, c.report, c.cfg["release"]["remote"]
    if wipe := sdlc.closing._cleanup_plan(c.cfg, c.cfg, _number(c)):
        report["cleanup"] = c.wipe = wipe
    c.plan = {"on": False, "remote": remote, "branch": c.trunk,
              "off_because": "this drop makes no commit"}  # fmt: skip
    report["push"] = c.plan
    c.start = sdlc.BASE_REF + branch
    c.sha = sdlc._git(main, "rev-parse", "--short", branch) or "?"
    there = sdlc._git(main, "rev-parse", "--verify", "-q", f"refs/remotes/{remote}/{branch}")
    if there or (c.entry or {}).get("pushed"):
        report["branch_left"] = (
            f"{branch} was pushed to {remote} and stays there, and another clone's status lists it "
            f"until it goes: `git push {remote} --delete {branch}`"
        )
    steps = [
        ("verify", _step_verify_drop),
        ("archive", sdlc.closing._step_archive),
        ("keep commits", _step_keep_drop),
        ("remove worktree", sdlc.closing._step_remove_worktree),
        ("delete branch", sdlc.closing._step_delete_branch),
    ]
    if c.check_only:
        names = [name for name, _ in steps] + (["cleanup"] if wipe and wipe["runs"] else [])
        report["skipped"] = [f"{name} (--check)" for name in names]
        return sdlc.closing._emit(report, 0)
    return sdlc.closing._run_close_steps(c, steps)


def _step_verify_drop(c: sdlc.closing._Close) -> str | None:
    c.verified = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
    return sdlc.closing._step_verify(c)


def _step_keep_drop(c: sdlc.closing._Close) -> str | None:
    # A session may have committed since the archive was read from the folder: the issue lacks it.
    if sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") != c.verified:
        return f"{c.branch} got a commit its issue doesn't have: close again"
    ref = sdlc.KEPT_REF + c.branch
    c.report["kept"] = ref
    return sdlc._git_err(c.main, "update-ref", ref, c.verified)


# ------------------------------------------------ landing directly
#
# 682: where the base branch lands through pull requests and `[git] direct` names a role the
# signed-in account holds, close's question offers `yes, land it directly`. Its run pushes the
# change's `Close` commit to the remote's base branch before anything here moves, recorded first as
# `direct` in the change's `sdlc.PROPOSALS` entry, then finishes as a merged pull request's close
# does. GitHub's reply to the push is the authority: `[git] direct` only decides who is asked.

DIRECT_ANSWER = "yes, land it directly"
ROLE_TIMEOUT = 10.0  # seconds the role's read may take; past them nothing is offered


def _direct_offer(c: sdlc.closing._Close) -> None:
    """Whether `yes, land it directly` is offered, into `c.direct`: `direct_reading()`'s, but for a
    change already proposed, which finishes through its pull request."""
    proposed = c.entry is not None
    c.direct = direct_reading(
        c.main, c.cfg, c.trunk, c.remote, c.tip,
        f"{c.branch} is proposed already, so it finishes through its pull request" if proposed
        else None,
    )  # fmt: skip


def direct_reading(
    main: Path, cfg: dict, trunk: str, remote: str, tip: str | None, before: str | None = None
) -> dict | None:
    """Whether a direct landing is offered: `{floor, role, offered, why}`, or None with `[git]
    direct` unset; never, and no role read, with it `none` (782 R1). The key and `land` are read
    at the remote's base tip, `tip`, when this repo holds it, else at the base branch here, never
    a change's own config or the main checkout's file; the role through the tracker, now, never
    from a cache. `before`, why nothing is offered in place of reading the role. Close's `--check`
    and run (`_direct_offer()`) and `pr-check` (686) read it alike."""
    held = sdlc.closing._held_here(main, tip)
    ref, where = (tip, f"{remote}'s {trunk}") if held else (f"refs/heads/{trunk}", trunk)
    at = sdlc._config_at(main, ref)
    if at is None:
        return {"floor": None, "role": None, "offered": False,
                "why": f"{sdlc.HOST_DIR}/config.toml on {where} won't parse, so who may land "
                       "directly can't be read"}  # fmt: skip
    floor = at["git"]["direct"]
    if floor is None:
        return None
    if floor == sdlc.DIRECT_NOBODY:
        return {"floor": floor, "role": None, "offered": False,
                "why": f"[git] direct on {where} names nobody"}  # fmt: skip
    direct = {"floor": floor, "role": None, "offered": False, "why": None}
    found = sdlc.tracker(main, cfg)
    if at["git"]["land"] != "pr":
        why = f"{where} lands changes here, not through a pull request"
    elif before:
        why = before
    elif not hasattr(found, "permission"):
        why = "the tracker can't read the account's role on the repo"
    else:
        read = found.permission(ROLE_TIMEOUT)
        role = read["role"] if read["role"] in sdlc.ROLES else None
        direct["role"] = role
        if role is None:
            why = f"the account's role on the repo couldn't be read: {read['why']}"
        elif sdlc.ROLES.index(role) < sdlc.ROLES.index(floor):
            why = f"the account's role on the repo is {role}, below {floor}, [git] direct's floor"
        else:
            why = None
    return {**direct, "offered": why is None, "why": why}


def _direct_key(commands: dict, commit: str) -> str:
    """The key `--check` prints with `yes, land it directly`: the same deploy and cleanup as the
    proposal's, the way, so it never equals `approves`, and the change's `commit`, so a commit
    added to its branch after the question is never pushed on that yes."""
    return sdlc.closing._commands_key({**commands, "way": "direct", "commit": commit})


def _direct_preview(c: sdlc.closing._Close, ran: dict) -> str:
    """What `yes, land it directly` approves, for its preview: what the push sends, the coming
    `Close` first, then the change's own commits; what the landing deletes from the main checkout;
    then the deploy and the cleanup it runs."""
    since = c.tip if sdlc.closing._held_here(c.main, c.tip) else c.trunk
    ours = sdlc._git(c.main, "log", "--format=%h %s", f"{since}..{c.branch}") or ""
    lines = [f"Pushed to {c.remote}'s {c.trunk} now, whatever [git] push says, never forced:",
             f"(new) Close {c.branch}", *ours.splitlines(), *_base_moves(c)]  # fmt: skip
    lines += [f"Then runs its deploy: {ran['deploy']}"] if ran["deploy"] else []
    lines += [f"Then runs: {ran['cleanup']}"] if ran["cleanup"] else []
    return sdlc._preview_cut("\n".join(lines), None)


def _direct_unasked(c: sdlc.closing._Close) -> str | None:
    """Why a `--way direct` run refuses before anything is read, or None: a change already proposed,
    `--unrecorded` beside it, or no key from `yes, land it directly`. A rerun on a direct record,
    which a handoff makes, goes on."""
    if (c.entry or {}).get("direct"):
        return None
    if c.entry is not None:
        return (f"{c.branch} is proposed already, so it finishes through its pull request: close "
                "it without --way. Nothing was written")  # fmt: skip
    if c.tidy:
        return "--unrecorded finishes a merged pull request, never a direct landing"
    if not c.asked:
        return (f"--way direct runs only with the key `--check` printed with `{DIRECT_ANSWER}`. "
                "Nothing was written: close --check again and ask")  # fmt: skip
    return None


def _land_direct(c: sdlc.closing._Close) -> int:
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
            f"{c.branch} doesn't hold {c.remote}'s {c.trunk} ({c.tip[:10]}), which moved since it "
            f"was shipped, and a direct landing never rebases what ship gated. Nothing was "
            f"written: ship it again on the new base (/sdlc:ship {_number(c)}), or answer `yes` "
            "to propose it"
        )
    if found := found + _landing_refusals(c):
        return sdlc.closing._refuse(c, *found)
    with sdlc.closing._main_lock(c.main):
        if held := sdlc.closing._open_deploys(c):
            return sdlc.closing._refuse(c, *held)
        if sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") != commit:
            return sdlc.closing._refuse(c, f"{c.branch} moved since the question named "
                                        f"{commit[:10]}. Nothing was written: close --check "
                                        "again and ask")  # fmt: skip
        if err := sdlc.closing._step_verify(c):
            return sdlc.closing._refuse(c, err)
        made, why = _pr_commit(c, commit, again=False, way="direct")
        if why:
            return sdlc.closing._refuse(c, f"its Close commit wasn't made: {why}")
        c.report["done"].append("commit")
        made = {k: made[k] for k in ("commit", "commits", "base")} | {"direct": made["close"]}
        _keep_unknown(c)
        if err := sdlc.closing._save(c, **made, approved=ran):
            return sdlc.closing._refuse(c, err)
    c.state = c.report["state"] = "direct"  # as the record now says
    return _push_direct(c)


def _push_direct(c: sdlc.closing._Close) -> int:
    """Push the change's recorded `Close` to the remote's base branch, unforced, whatever `git.push`
    says: the answer that ran this named the push. A push git calls failed is checked against the
    remote before anything is forgotten: the `Close` there finishes, absent it is forgotten and
    refused in git's words, and an unread remote keeps the record for a rerun to settle."""
    close, n = c.entry["direct"], _number(c)
    if err := sdlc.closing._push(c.main, c.remote, f"{close}:refs/heads/{c.trunk}"):
        ref = f"refs/remotes/{c.remote}/{c.trunk}"
        made = sdlc.closing._ask_remote(
            c.main, "fetch", "-q", c.remote, f"+refs/heads/{c.trunk}:{ref}"
        )
        if made.returncode != 0:
            return sdlc.closing._refuse(
                c, f"pushing {c.branch}'s Close commit to {c.remote}'s {c.trunk} failed ({err}), "
                   f"and {c.remote} couldn't be read after it ({made.stderr.strip()}), so whether "
                   f"it landed isn't known. Its record is kept: close again (/sdlc:close {n}), "
                   f"which reads {c.remote} and settles it",
            )  # fmt: skip
        tip = sdlc._git(c.main, "rev-parse", "--verify", "-q", ref) or ""
        if sdlc._git(c.main, "merge-base", "--is-ancestor", close, tip) is None:
            sdlc.closing._forget_proposal(c)
            return sdlc.closing._refuse(
                c, f"{c.remote} refused the push of {c.branch}'s Close commit to {c.trunk}: "
                   f"{err.rstrip('.')}. "
                   f"Nothing changed here or there. Run /sdlc:close {n} again, or answer `yes` to "
                   "propose it",
            )  # fmt: skip
    c.report["done"].append("push base")
    return _finish_direct(c)


def _resume_direct(c: sdlc.closing._Close) -> int:
    """A rerun on a direct record (682), the remote's base just fetched: finish it when that holds
    the recorded `Close`, else forget the record, so the next `--check` asks afresh."""
    close = c.entry["direct"]
    if sdlc._git(c.main, "merge-base", "--is-ancestor", close, c.tip or "") is not None:
        return _finish_direct(c)
    sdlc.closing._forget_proposal(c)
    return sdlc.closing._refuse(c, f"nothing landed: {c.remote}'s {c.trunk} doesn't hold "
                                f"{c.branch}'s Close commit {close[:10]}, so its direct landing is "
                                "forgotten. Close again, and it asks afresh")  # fmt: skip


def _finish_direct(c: sdlc.closing._Close) -> int:
    """Finish a change whose `Close` the remote's base holds, as `_finish()` does a merged one:
    the local base fast-forwarded to the remote's, the landing checked, the register on issues
    written, the change archived and its landing recorded, its worktree and branch removed, then
    the deploy and the cleanup the yes named, read from the base before the change. It pushes and
    commits nothing, and a fast-forward git refuses keeps the record for a rerun."""
    entry = c.entry
    plans = _plans_at(c, entry["base"])
    ran = sdlc.closing._commands(plans)
    if ran != (entry.get("approved") or {"deploy": None, "cleanup": None}):
        return sdlc.closing._refuse(c, f"{c.trunk} came with another deploy or cleanup than the "
                                    "yes named: run them by hand if they are wanted, then close "
                                    "again")  # fmt: skip
    c.deploy, c.wipe = plans["deploy"], plans["cleanup"]
    c.report.update({k: v for k, v in plans.items() if v}, way="direct")
    c.plan = {"on": False, "remote": c.remote, "branch": c.trunk,
              "off_because": "pushed directly, before the finish"}  # fmt: skip
    c.report["push"] = c.plan
    c.start = sdlc.BASE_REF + c.branch
    sdlc._git(c.main, "update-ref", c.start, entry["base"])
    c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
    if sdlc.register_of(c.main) is not sdlc.register_github:
        # The `Close` the remote now holds was the file register's write: its ids are final.
        sdlc.closing._say_renumbered(c.report, c.report.get("renumbered") or {}, True)
    try:
        return sdlc.closing._run_close_steps(c, _direct_steps(c))
    finally:
        sdlc.closing._let_deploy_go(c)


def _direct_steps(c: sdlc.closing._Close) -> list[tuple[str, object]]:
    # The steps of a direct landing's finish, which its `--check` lists too (739 R12): the
    # register on GitHub issues is written once the remote holds the `Close` (558 R11).
    register = (
        [("register", _step_register)] if sdlc.register_of(c.main) is sdlc.register_github else []
    )
    return [
        ("merge", _step_take_direct),
        ("verify", _step_direct_shape),
        *register,
        ("archive", sdlc.closing._step_archive),
        ("record landing", _step_record_landing),
        ("remove worktree", sdlc.closing._step_remove_worktree),
        ("delete branch", sdlc.closing._step_delete_branch),
    ]


def _step_take_direct(c: sdlc.closing._Close) -> str | None:
    # The remote's base, read again: what others pushed since comes in with the change's `Close`.
    if not c.entry.get("landed") and (held := sdlc.closing._open_deploys(c)):
        return "; ".join(held)
    if why := sdlc.closing._read_base(c):
        return why
    if ahead := sdlc.closing._local_ahead(c):
        return ahead[0]
    return sdlc.closing._move_base(c)


def _step_direct_shape(c: sdlc.closing._Close) -> str | None:
    # The `Close` on the base's own line, the change's commits right before it, and the branch
    # still at the commit it was built on.
    entry = c.entry
    close, commit, base = entry["direct"], entry["commit"], entry["base"]
    line = (sdlc._git(c.main, "rev-list", "--first-parent", f"{base}..{c.tip}") or "").split()
    ours = (sdlc._git(c.main, "rev-list", f"{base}..{commit}") or "").split()
    if close not in line or line[line.index(close) + 1 :] != ours:
        return (f"{close[:10]} isn't on {c.trunk}'s own line with {c.branch}'s commits right "
                f"before it, so release and the retrospective wouldn't count it")  # fmt: skip
    if sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") != commit:
        return (f"{c.branch} got a commit since its Close was pushed: keep it on a branch of its "
                f"own (`git -C {c.tree} branch <name>`), put {c.branch} back with `git -C {c.tree} "
                f"reset --keep {commit}`, and close again")  # fmt: skip
    return sdlc.closing._step_verify(c)


def _check_direct(c: sdlc.closing._Close) -> int:
    """`--check` on a direct record: the finish, asking nothing while the deploy and the cleanup
    are the ones the yes named, or, once the remote's base is read and lacks the `Close`, the record
    forgotten by the run."""
    entry, report = c.entry, c.report
    close = entry["direct"]
    held = sdlc.closing._held_here(c.main, c.tip)
    lacks = held and sdlc._git(c.main, "merge-base", "--is-ancestor", close, c.tip) is None
    ran = sdlc.closing._commands(_plans_at(c, entry["base"]))
    if lacks:
        names = ["forget"]
    else:
        names = [name for name, _ in _direct_steps(c)]
        names += [name for name, command in ran.items() if command]
        report.update({k: v for k, v in _plans_at(c, entry["base"]).items() if v})
        if ran != (entry.get("approved") or {"deploy": None, "cleanup": None}):
            report["refusals"].append(f"{c.trunk} came with another deploy or cleanup than the "
                                      "yes named")  # fmt: skip
    report["skipped"] = [f"{name} (--check)" for name in names]
    report["asks"] = False
    return sdlc.closing._emit(report, 1 if report["refusals"] else 0)


# ------------------------------------------------ the question


def _question(c: sdlc.closing._Close, step: str) -> str:
    """The question close's WAIT asks for this run, word for word: everything the run does, and,
    while the change isn't merged, everything a later run does without asking again."""
    b, base, remote, n = c.branch, c.trunk or c.cfg["git"]["base"], c.remote, _number(c)
    pr = f"#{(c.entry or {}).get('number')}"
    tidy = "archive it to its GitHub issue, remove its worktree and delete its branch"
    if sdlc.register_of(c.main) is sdlc.register_github:
        # Its entries are GitHub writes, made once merged, never in a commit (558 R11).
        tidy = f"file and retire its register entries on GitHub issues, {tidy}"
    named = _named(c.fold) if c.fold else ""
    shipped = " and with what was shipped since" if step == "fold again" else ""
    later = (
        f"then, on a later /sdlc:close {n}, bring that branch up to date with a leased push if "
        f"{base} has moved, or, once merged, fast-forward {base}, {tidy}"
    )
    asked = {
        "propose": (
            f'Propose {b}: push its branch with its "Close {b}" commit to {remote} and open a pull '
            f"request into {base}, which GitHub merges by rebase once its rules pass; {later}"
        ),
        "again": (
            f"Propose {b} again: push what was shipped since to its branch on {remote} with a "
            f"lease and update {pr}, which GitHub merges by rebase once its rules pass; {later}"
        ),
        "fold": (
            f"Fold what others pushed to {b}'s branch on {remote} into its own commit, none of "
            f"them gated or reviewed here: {named}; then bring the branch up to date with "
            f"{base}{shipped}, push it with a lease and update {pr}, which GitHub merges by "
            f"rebase once its rules pass; {later}"
        ),
        "wait": f"Keep {b} waiting on {pr}; {later}",
        "finish": f"Finish {b}, merged as {pr}: fast-forward {base} to {remote}'s, {tidy}",
        "unrecorded": (
            f'Finish {b} without its record: {pr} merged without its own "Close {b}" commit, '
            f"{UNCOUNTED}. Fast-forward {base} to {remote}'s, {tidy}"
        ),
        "drop": (
            f"Close dropped {b}: withdraw {pr if pr != '#None' else 'any pull request it has'}, "
            f"archive it to its GitHub issue and close it as not planned, record a "
            f'"Drop {b}" commit on {base} that changes no files, then remove its worktree and '
            "delete its branch"
        ),
    }[step.removesuffix(" again")]
    if step == "drop" and c.apart:
        shown = pr if pr != "#None" else "any pull request it has open"
        return (
            f"Close dropped {b}: withdraw {shown}, "
            f"{sdlc.closing.drop_clause(c.main, c.cfg, b)}? (yes / no)"
        )
    if step == "drop":
        push = sdlc.closing._push_plan(c.main, c.cfg, "close")
        asked += f", then push {base} to {push['remote']}" if push["on"] else ""
        wipe = sdlc.closing._cleanup_plan(c.cfg, c.cfg, n)
        ran = {"deploy": None, "cleanup": wipe["command"] if wipe and wipe["runs"] else None}
    else:
        ran = sdlc.closing._commands(c.shown)
    runs = f", then run its deploy {ran['deploy']} from the main checkout" if ran["deploy"] else ""
    runs += f", then run {ran['cleanup']}" if ran["cleanup"] else ""
    if step == "propose" and (c.direct or {}).get("offered"):
        return (
            f'{asked}{runs}? Or land it directly: push its "Close {b}" commit to {remote}\'s '
            f"{base} now, whatever [git] push says and never forced, then fast-forward {base}, "
            f"{tidy}{runs} (yes / {DIRECT_ANSWER} / no)"
        )
    return f"{asked}{runs}? (yes / no)"


def _covered(c: sdlc.closing._Close, again: bool) -> bool:
    """Whether the yes that proposed the change covers this run whole: the same change, with the
    deploy and the cleanup that yes named. `--unrecorded` is always a question of its own, and so
    is every fold (`_agreed()`)."""
    return (
        not c.tidy
        and sdlc.proposals(c.main).get(c.branch, {}).get("number") is not None
        and _agreed(c, sdlc.closing._commands(c.shown))
        and (again or c.state != "stale")
    )


def _check_pr(c: sdlc.closing._Close) -> int:
    """`--check` for a change that lands through a pull request: every refusal the run would give
    that can be read without fetching the base branch, then its question, whether it needs asking
    (`asks`), and the question's preview."""
    report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
    if c.state == "closed":
        report["asks"] = False
        return _say_closed(c)
    if c.state == "direct":
        return _check_direct(c)
    proposing = c.state is None or c.state in table["refreshes"]
    again = not _shipped_again(c)
    if proposing:
        report["refusals"] += _proposal_refusals(c)
        step = "again" if c.state else "propose"
        if c.state is None:
            _direct_offer(c)
        if c.direct:
            report["direct"] = dict(c.direct)
        names = ["commit", "push branch", "pull request"]
        if c.fold:
            step, names = "fold" if again else "fold again", ["fold", *names]
            report["fold"] = {"tip": c.fold["tip"], "commits": [
                {k: v for k, v in f.items() if k != "email"} for f in c.fold["commits"]
            ]}  # fmt: skip
    elif c.state == "proposed":
        report["refusals"] += _foreign_commits(c)
        step, names = "wait", []
        _say_next(c)
    else:
        report["refusals"] += sdlc.closing._local_ahead(c)
        report["refusals"] += [] if c.entry.get("landed") else sdlc.closing._open_deploys(c)
        report["refusals"] += _unmerged(c)
        held = sdlc.closing._held_here(c.main, c.tip, c.answer.get("sha"))
        wrong = _merged_shape(c, trees=False) if held else None
        if wrong and not c.tidy:
            report["refusals"].append(f"{wrong}, {UNCOUNTED}. `sdlc.py close {_number(c)} "
                                      "--unrecorded` finishes it")  # fmt: skip
        step = "unrecorded" if c.tidy else "finish"
        names = [name for name, _ in _finish_steps(c)]
    ran = sdlc.closing._commands(c.shown)
    if not proposing and c.state != "proposed":
        names += [name for name, command in ran.items() if command]
    report.update({k: v for k, v in c.shown.items() if v})
    report["skipped"] = [f"{name} (--check)" for name in names]
    if report["refusals"]:
        return sdlc.closing._emit(report, 1)
    lines = []
    if proposing:
        title, body = _pr_text(c)
        report["pr"] = {**report.get("pr", {}), "title": title, "body": body}
        lines = [title, "", *body.splitlines()]
    elif c.state == "proposed":
        lines = [report["next"]]
    # First, so a long pull request never cuts them off.
    folds = [
        f"Folded into the change: {f['author']}: {f['subject']} "
        f"({', '.join(map(_one_line, f['paths']))})"
        for f in (c.fold or {}).get("commits", [])
    ]
    if moves := [*folds, *_base_moves(c)]:
        lines = [*moves, *([""] if lines else []), *lines]
    report["asks"] = not _covered(c, again)
    if report["asks"]:
        report["question"] = _question(c, step)
        report["approves"] = sdlc.closing._commands_key(ran, c.fold)
        report["preview"] = sdlc._preview_cut("\n".join(lines), None)
    if report["asks"] and step == "propose" and (c.direct or {}).get("offered"):
        commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
        report["direct"].update(approves=_direct_key(ran, commit), preview=_direct_preview(c, ran))
    return sdlc.closing._emit(report, 0)


def _base_moves(c: sdlc.closing._Close) -> list[str]:
    """What this run and the one that finishes the change do to the main checkout, for the preview:
    that the base branch moves, when it does now, and each file its moves delete from the disk,
    the change's own and a fixup's among them, since the run that lands those asks nothing.
    `deletes` holds them, with `unknown` beside them while the remote's base branch isn't
    fetched."""
    moves = c.state != "proposed" and sdlc._git(c.main, "rev-parse", c.trunk) != c.tip
    held = sdlc.closing._held_here(c.main, c.tip)
    since = sdlc._git(c.main, "merge-base", c.trunk, c.branch) or c.trunk
    found = [sdlc.closing._ff_deletions(c.main, c.tree, since, c.branch)]
    found += [sdlc.closing._ff_deletions(c.main, c.tree, c.trunk, c.tip)] if moves and held else []
    gone = {key: sorted({p for each in found for p in each.get(key, [])})
            for key in ("ignored", "other")}  # fmt: skip
    gone["other"] = sorted({*gone["other"], *(c.fold["deletes"] if c.fold else [])})
    # Another change's removal of a file this one ignores is the one deletion, said once.
    gone["other"] = [p for p in gone["other"] if p not in gone["ignored"]]
    unknown = [each["unknown"] for each in found if "unknown" in each]
    said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}."] if moves and held else []
    if moves and not held:
        unknown.append(f"{c.remote}'s {c.trunk} isn't fetched yet")
        said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}, not fetched yet, so what others' "
                "changes there delete from the main checkout can't be listed."]  # fmt: skip
    if moves or any(gone.values()) or unknown:
        c.report["deletes"] = {**gone, **({"unknown": "; ".join(unknown)} if unknown else {})}
    for key, why in (("ignored", "now ignored"), ("other", "removed")):
        said += [f"Deleted from the main checkout ({why}): {_one_line(p)}" for p in gone[key]]
    return said


# ------------------------------------------------ what a repo needs first

GIT_NEEDED = (2, 40)  # `git merge-tree --write-tree --merge-base`, which the shape check runs


def _found(name: str, state: bool | None, do: str) -> dict:
    """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
    unless it is met."""
    said = {True: "met", False: "unmet", None: "unknown"}[state]
    return {"name": name, "state": said, **({} if state else {"do": do})}


def _numbers_line(main: Path, found, unread: str | None) -> dict:
    """`pr-check`'s `numbers above history` (595): met when GitHub's next issue number stands above
    every change number the repo has used, which `ids_from: github` would otherwise hand out again:
    `.sdlc/last-id`, the change folders, the open changes' worktrees, and each `Close` or `Drop`
    commit. Unknown, never guessed, when GitHub can't be read (`unread`, why) or no tracker reads
    it. It names the way on, and files nothing to pad the count."""
    guess = found.next_guess() if not unread and hasattr(found, "next_guess") else None
    if guess is None:
        return _found("numbers above history", None, unread or "GitHub couldn't be read")
    used = max(sdlc.read_last_id(main) or 0, sdlc._highest(main), sdlc._worktree_highest(main),
               sdlc._history_highest(main))  # fmt: skip
    short = used - guess + 1
    return _found(
        "numbers above history", short <= 0,
        f"GitHub's next issue is #{guess}, but changes have used numbers up to {used:03d}: open "
        f"and close {short} issue{'s' if short > 1 else ''} on GitHub, or wait until its "
        f"numbers pass {used}, so no change takes a number twice",
    )  # fmt: skip


def _merge_requirements(found, trunk: str, unread: str | None) -> dict:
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


def _part_closed(main: Path, trunk: str) -> list[str]:
    """The changes a stopped close left part way: landed on the base branch with their folder still
    in its tree, or closed there with their worktree still here."""
    work = f"{trunk}:{sdlc.work_rel(main)}"
    held = (sdlc._git(main, "ls-tree", "--name-only", work) or "").splitlines()
    subjects = (sdlc._git(main, "log", "--first-parent", "--format=%s", trunk) or "").splitlines()
    left = [b for _, b in sdlc.worktrees(main) if b and f"Close {b}" in set(subjects)]
    return sorted({*(n for n in held if sdlc.DIR_RE.match(n)), *left})


def _base_line(main: Path, trunk: str, remote: str) -> tuple[dict, str | None]:
    """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
    fetched. A remote with no such branch yet says to push it there first (603 R6). A local base
    only behind is the one line marked `behind` (683 R9), which `land-check` lets through and
    `train --begin` pulls first. With it, the remote's tip, or None where it can't be read."""
    name = "base branch"
    made = sdlc.closing._ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
    if made.returncode != 0:
        return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}"), None
    theirs = sdlc.closing._listed_tip(made.stdout, trunk)
    if theirs is None:
        first = f"`git push -u {remote} {trunk}`, so a pull request has a base to go into"
        said = f"{remote} has no {trunk} yet: push it there first, {first}"
        return _found(name, False, said), None
    ours = sdlc._git(main, "rev-parse", trunk)
    return _base_said(main, trunk, remote, theirs, ours), theirs


def _base_said(main: Path, trunk: str, remote: str, theirs: str, ours: str | None) -> dict:
    """`_base_line()`'s line once the remote's tip, `theirs`, is read."""
    name = "base branch"
    if theirs == ours:
        return _found(name, True, "")
    since = theirs if sdlc.closing._held_here(main, theirs) else f"refs/remotes/{remote}/{trunk}"
    ahead = (sdlc._git(main, "log", "--format=%h %s", f"{since}..{trunk}") or "").splitlines()
    if ahead:
        return _found(name, False, f"{trunk} has commits {remote} lacks ({'; '.join(ahead)}): "
                      "push them with /sdlc:publish, or set them aside on a branch")  # fmt: skip
    behind = _found(name, False, f"{trunk} is behind {remote}'s: run `sdlc.py pull-base`, or "
                    f"`git pull --ff-only` on {trunk}")  # fmt: skip
    return {**behind, "behind": True}


# The landing question's evidence (603): how far back `pr-check --setup` counts the people with
# commits on the base branch, how many make a team, and how long each of GitHub's reads may take.
LAND_DAYS = 90
LAND_TEAM = 2
LAND_FACTS_TIMEOUT = 15.0
LAND_FACTS = ("requires_pr", "protected", "organisation", "authors")


def _any(*values: bool | None) -> bool | None:
    """Three-valued or: true when one is, false when all are, else undetermined."""
    return True if True in values else False if all(v is False for v in values) else None


def _all(*values: bool | None) -> bool | None:
    """Three-valued and: false when one is, true when all are, else undetermined."""
    return False if False in values else True if all(v is True for v in values) else None


def land_advice(facts: dict) -> tuple[str | None, str]:
    """(recommend, why) for setup's landing question (603 R4): `requires_pr or (organisation and
    a team)` in three-valued logic, a definite true `pr`, a definite false `local`, anything
    undetermined None. A base branch that takes no push without a pull request would strand a
    local landing; an organisation's repo with `LAND_TEAM` people committing is where a review
    usually pays. A `capped` count is a lower bound, so it can only make the result true."""
    authors, capped = facts.get("authors"), facts.get("capped")
    if authors is None:
        team = None
    elif authors >= LAND_TEAM:
        team = True
    else:
        team = None if capped else False
    recommend = _any(facts.get("requires_pr"), _all(facts.get("organisation"), team))
    if recommend:
        if facts.get("requires_pr"):
            return "pr", "the base branch takes no push without a pull request"
        many = f"{authors} or more" if capped else str(authors)
        return "pr", f"an organisation owns the repo, and {many} people committed to it lately"
    if recommend is False:
        return "local", "nothing read points to pull requests: changes land here, as today"
    why = facts.get("why") or {}
    unread = [f"{k}: {why.get(k) or 'unread'}" for k in ("requires_pr", "organisation", "authors")
              if facts.get(k) is None]  # fmt: skip
    return None, "; ".join(unread) or "the commits read up to the cap leave the team's size unknown"


def _land_facts(found, trunk: str | None, away: str | None, target: str) -> dict:
    """The facts `land_facts()` reads, with the base and the window; each None, with why, where
    there is no base branch, no tracker to read them or none that can run here."""
    said = {"base": trunk, "days": LAND_DAYS}
    if not trunk:
        why = "no base branch"
    elif away:
        why = away
    elif not hasattr(found, "land_facts"):
        why = f"archive.target {target!r} reads none of them"
    else:
        since = (datetime.now(UTC) - timedelta(days=LAND_DAYS)).strftime("%Y-%m-%dT00:00:00Z")
        return {**found.land_facts(trunk, since, LAND_FACTS_TIMEOUT, enough=LAND_TEAM), **said}
    blank = dict.fromkeys(LAND_FACTS)
    return {**blank, "capped": False, "why": dict.fromkeys(LAND_FACTS, why), **said}


# What a `pr` answer at setup brings (782 R7): the `[git] direct` it writes, and the clause setup's
# question carries where it would turn auto-merge on, with its yes options' preview, each naming
# the repo (794 R2).
PR_DEFAULT_DIRECT = "admin"
AUTO_MERGE_OFFER = 'and turn on "Allow auto-merge" in {repo}\'s settings on GitHub'
AUTO_MERGE_PREVIEW = (
    'Turns on "Allow auto-merge" on GitHub at once, for the whole of {repo}, and git can\'t undo '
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
    return {"direct": PR_DEFAULT_DIRECT, "auto_merge": auto}


def cmd_pr_check(root: Path, setup: bool = False) -> int:
    """What a repo needs before `[git] land = "pr"` (527 R29), each `met`, `unmet` or `unknown`
    with what to do; then `advice`, what only helps. It reads the remote and GitHub, and changes
    nothing in either or here. Exit 1 when a prerequisite is unmet, whatever the advice says.
    `direct`, whether a direct landing is offered (`direct_reading()`, close's own reading), or
    null with `[git] direct` unset or the base landing here (686 R1): it changes neither.

    With `setup`, the evidence for setup's landing question as well (603 R5): `facts`
    (`_land_facts()`), `recommend` and `recommend_why` (`land_advice()`), `assumed`, and what a
    `pr` answer brings (`_pr_defaults()`, 782 R7), the one part that reads the role. With no
    config file, the prerequisites are judged against what a first setup's yes would write, the
    GitHub tracker and, with no register file, the register on issues, each named in `assumed`."""
    main = sdlc.main_root(root)
    cfg, _, _ = sdlc.load_config(main)
    assumed: dict[str, str] = {}
    if setup and not (main / sdlc.HOST_DIR / "config.toml").is_file():
        assumed["archive.target"] = cfg["archive"]["target"] = "github"
        if not sdlc.register_path(sdlc.work_dir(main)).is_file():
            assumed["register.backend"] = cfg["register"]["backend"] = "issues"
    trunk, remote, target = cfg["git"]["base"], cfg["release"]["remote"], cfg["archive"]["target"]
    found = sdlc.tracker(main, cfg)
    opens = hasattr(found, "propose") and hasattr(found, "proposal")
    away = found.unavailable() if opens else None
    allows = found.proposal(None) if opens and not away else {}
    why = allows.get("why") or away or f"archive.target {target!r} opens no pull requests"
    unread = f"GitHub couldn't be read: {why}"
    here = sdlc._git(main, "remote", "get-url", remote) is not None
    ours = re.search(r"(\d+)\.(\d+)", sdlc._git(main, "version") or "")
    needed = ".".join(map(str, GIT_NEEDED))
    based = sdlc.trunk_refusal(main, trunk, cfg["git"]["base_source"])
    part = _part_closed(main, trunk) if not based else []
    open_ = [sdlc.deploy_line(name, entry, running=sdlc.deploy_running(main, name))
             for name, entry in sorted(sdlc.deploy_record(main).items())]  # fmt: skip
    signed = allows.get("signed_in")
    stands = sdlc.backend_problem(cfg)
    tip = None
    if based:
        base = _found("base branch", False, based)
    elif here:
        base, tip = _base_line(main, trunk, remote)
    else:
        base = _found("base branch", None, f"there is no remote {remote!r} to compare it with")
    required = [
        _found("tracker", opens and not away,
               away or f'set [archive] target = "github": {target!r} opens no pull requests'),
        _found("numbers", sdlc.ids_mode(main, cfg) == "github",
               'number changes by GitHub\'s issues: set [archive] target = "github"'),
        _numbers_line(main, found, None if opens and not away else unread),
        _found("register", cfg["register"]["backend"] == "issues" and not stands,
               stands or "move the register to GitHub's issues: /sdlc:setup register"),
        _found("remote", here, f"add a remote named {remote!r}, or set release.remote"),
        _found("gh signed in", signed, "run `gh auth login`" if signed is False else unread),
        _found("rebase merging", allows.get("rebase"),
               'turn on "Allow rebase merging" in the repo\'s settings on GitHub'
               if allows.get("rebase") is False else unread),
        _found("git", bool(ours) and tuple(map(int, ours.groups())) >= GIT_NEEDED,
               f"update git to {needed} or later"),
        base,
        _found("closes", not part, "finish each change part way through a close: "
               + ", ".join(f"/sdlc:close {n.split('-')[0]}" for n in part)),
        _found("deploys", not open_, "; ".join(open_)),
    ]  # fmt: skip
    named = (sdlc._config_at(main, f"refs/heads/{trunk}") or {}) if trunk and not based else {}
    if trunk and not based:
        reqs = _merge_requirements(found, trunk, unread if not opens or away else None)
    else:
        reqs = {"checks": [], "reviews": 0, "whole": False, "why": based or "no base branch"}
    if checks := named.get("git", {}).get("pr_checks"):
        required.append(_required_line(reqs, trunk, checks))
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
        _waits_line(reqs, trunk),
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
                   "assumed": assumed,
                   "pr_defaults": _pr_defaults(found, allows, target == "github")}  # fmt: skip
    sdlc.closing._emit(report, 0)
    return 1 if any(p["state"] == "unmet" for p in required) else 0
