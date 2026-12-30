"""land_record — a record through a pull request (554), for a repo whose base branch sets `[git]
land = "pr"`: a retrospective, a setup refresh and a register move (589), one path for all three,
and one of the ways of landing `closing.py`'s docstring describes, whose contract is its entry's,
`_record_pr()`.

`retro.cmd_retro_commit()`, `sdlc.cmd_setup_commit()` and `sdlc.cmd_register_move()` each hand it a
`_RecordPr`, and it proposes the commit (`_propose_record()`), waits (`_wait_record()`), makes it
again on a base branch that moved (`_refresh_record()`) or finishes it (`_finish_record()`); one in
flight that was closed unmerged is ended by `_leave_record()`. It pushes only through
`closing.py`'s forced push, the record's own branch alone (`sdlc.RECORD_BRANCH_RE`), by
`_push_record()` and `_drop_record_branch()`.

`sdlc.py` loads this file by path and binds `sdlc` here to a live view of its own names right
after, as it does `closing.py`; what this code shares with close is read as `sdlc.closing.<name>`,
so the main lock stays one module's state and a test's stand-in reaches it; `tests/test_modules.py`
holds the line between the three. This repo lists the file in `[review] sensitive`.
"""

from __future__ import annotations

import difflib
import hashlib
import re
import tempfile
from collections.abc import Callable
from datetime import date
from pathlib import Path

sdlc = None  # sdlc.py's own names, bound by sdlc.py right after it loads this file


# ---------------------------------------------------------------- a record through a pull request
#
# `[git] land = "pr"` (554): a retrospective, a setup refresh and a register move (589), one path
# for all three. The commit is
# made off the checkout, from the files the skill wrote there, and pushed to a branch of its own;
# `sdlc.PROPOSED_REF` keeps it, and `sdlc.RECORDS` how far it got. Both are written before a file is
# put back, so what was approved is always in the checkout or under that ref. The merged commit is
# the record: finishing one makes none.

# The commit a proposed retrospective's figures were counted to, which its merge comes after.
COUNTED = "Sdlc-Counted"


class _RecordPr:
    """What the steps of a retrospective, a setup refresh or a register move through a pull request
    share, under the names of `_Close` that the readers of a base branch and its remote ask for:
    `of` is which of them, never `kind`, which is a close's (`shipped` or `dropped`) wherever this
    file reads it. The command that hands it over sets what a new one is made of: `subject`, the
    `paths` changed in the checkout, `build`, giving the files only the commit holds (the report),
    and the `drafts` read into those, which go once the commit is kept.

    A register move (589) sets three more. `prepare()`, run once the remote's base is known and
    unless the record is to be finished, reads that base's register and sets `terms`, what its yes
    is given on, folded into the key and kept in the record; it gives the refusals. `before()`, run
    after the yes and before the commit is made or made again, brings GitHub in line with that
    register: why not, or None. `remade()` gives the files a commit made again on the newer base
    holds, built on that base's tree in place of git's three-way merge. `shown(question, preview)`
    gives the question and the preview `--check` asks in their place."""

    def __init__(
        self, main: Path, cfg: dict, kind: str, land: str, check_only: bool, asked: str | None,
        report: dict,
    ) -> None:  # fmt: skip
        self.main, self.cfg, self.of, self.land = main, cfg, kind, land
        self.check_only, self.asked, self.report = check_only, asked, report
        self.trunk = cfg["git"]["base"] or ""
        self.remote = cfg["release"]["remote"]
        self.entry: dict | None = sdlc.record_proposals(main).get(kind)
        self.answer: dict | None = None  # the tracker's reading of the pull request
        self.stands: str | None = None  # `run_records.record_state()`'s
        self.tip: str | None = None  # the base branch's commit on the remote
        self.remote_branch: str | None = None  # the record's branch on the remote
        self.key = ""  # what a yes to this run covers
        self.subject = ""
        self.paths: list[str] = []
        self.build: Callable[[], dict[str, str]] = dict
        self.drafts: list[str] = []
        # A retrospective's `Sdlc-Seeds:` line on a register on issues (590 R10), or None.
        self.seeds: str | None = None
        self.terms: dict = {}
        self.prepare: Callable[[], list[str]] | None = None
        self.before: Callable[[], str | None] | None = None
        self.remade: Callable[[], dict[str, str | None]] | None = None
        self.shown: Callable[[str, str], tuple[str, str]] | None = None

    @property
    def table(self) -> dict:
        return sdlc.run_records.RECORD_LIFECYCLES[self.of]

    @property
    def fresh(self) -> bool:
        """Whether none in flight counts for this run: none was proposed, or its pull request was
        closed unmerged. A first run that stopped before opening one still counts."""
        return self.entry is None or (
            self.stands in self.table["begins"] and self.entry.get("number") is not None
        )

    @property
    def skill(self) -> str:
        return sdlc.RECORD_STEPS[self.of]

    @property
    def called(self) -> str:
        """The record in flight, as a refusal names it: its subject and its pull request."""
        entry = self.entry or {}
        shown = f", {entry['url']}" if entry.get("url") else ""
        return f"{entry.get('subject')}{shown}"


def _record_pr(r: _RecordPr, refused: list[str], unfit: list[str]) -> int | None:
    """Take a record one step further through its pull request, or with `--check` say what that step
    is and ask its question, writing and fetching nothing. None when it is a local commit after all:
    the key says `local`, and the one in flight was closed unmerged, which `_leave_record()` ends.

    One run: refuse what this checkout or the tracker can't do (`refused`), read the pull request,
    fetch the base branch, and act on `run_records.record_state()`: none, or a closed one, proposes
    what the checkout holds unless that is `unfit`; a stopped or `stale` one goes on, made again on
    a base that moved; `proposed` waits; `merged` finishes, whatever the key says by then."""
    r.report.update(land="pr", state=None)
    unknown = (
        f"[git] land is {r.land!r} on {r.trunk}, and {r.of}-commit knows only "
        f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and run {r.skill} again"
    )
    if r.entry is None and r.land not in sdlc.LAND_MODES:
        refused = [*refused, unknown]
    if refused := refused or _record_tracker(r):
        return sdlc.closing._refuse(r, *refused)
    if why := _read_record(r):
        return sdlc.closing._refuse(r, why)
    said = (r.answer or {}).get("state")
    r.stands = sdlc.run_records.record_state(r.entry, said, False)
    if r.fresh and r.land != "pr":
        return None if r.land == sdlc.LAND_MODES[0] else sdlc.closing._refuse(r, unknown)
    if why := sdlc.closing._read_base(r):
        return sdlc.closing._refuse(r, why)
    entry = r.entry or {}
    moved = r.tip != entry.get("base") or sdlc.record_unfinished(entry)
    r.stands = sdlc.run_records.record_state(r.entry, said, moved)
    r.report["state"] = r.stands
    if r.prepare is not None:
        if r.stands in r.table["finishes"]:
            r.terms = dict(entry.get("terms") or {})
        elif refusals := r.prepare():
            return sdlc.closing._refuse(r, *refusals)
    subject = r.subject if r.fresh else entry["subject"]
    r.key = sdlc.closing._commands_key(
        {"kind": r.of, "base": r.trunk, "remote": r.remote, "subject": subject,
         **r.terms})  # fmt: skip
    if r.stands in r.table["finishes"]:
        return _finish_record(r)
    if r.fresh:
        return _propose_record(r, unfit)
    if why := _second_record(r):
        return sdlc.closing._refuse(r, why)
    if r.stands is None or r.stands in r.table["refreshes"]:
        return _refresh_record(r)
    return _wait_record(r)


# ------------------------------------------------ what a record reads and refuses


def _record_tracker(r: _RecordPr) -> list[str]:
    """What this repo lacks for a record's pull request: a tracker with both methods that can run
    here, and a remote."""
    target = r.cfg["archive"]["target"]
    found = sdlc.tracker(r.main, r.cfg)
    if not (hasattr(found, "propose") and hasattr(found, "proposal")):
        why = f"{r.called} is proposed already" if r.entry else '[git] land = "pr" is set'
        return [f"{why}, which needs a tracker that opens pull requests, and archive.target "
                f"{target!r} doesn't: set that to github"]  # fmt: skip
    if why := sdlc.archive_unavailable(r.main, r.cfg):
        return [f"no pull request can be opened or read from here: {why}"]
    if sdlc._git(r.main, "remote", "get-url", r.remote) is None:
        return [f"no remote {r.remote!r} to push a branch to: set release.remote"]
    return []


def _read_record(r: _RecordPr) -> str | None:
    """Read the record's pull request into `r.answer`, and what it said into the record: why it
    can't be read, or None. A first run that stopped between opening it and recording it finds it by
    the branch, whose name no other clone gives."""
    entry = r.entry or {}
    ref = entry.get("number") or (entry.get("branch") if entry.get("pushed") else None)
    if ref is None:
        return None
    answer = sdlc.tracker(r.main, r.cfg).proposal(ref)
    if entry.get("number") is None:
        if answer["state"] not in ("open", "merged"):
            return None
        r.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    elif answer["state"] == "unknown":
        return (
            f"couldn't read pull request #{ref}: {answer['why']}. Nothing was changed: run "
            f"{r.skill} again once it can be read"
        )
    if not answer["auto_merge"]:
        # GitHub gives its reason only as auto-merge is asked for.
        answer = {**answer, "why": answer["why"] or (entry.get("seen") or {}).get("why")}
    r.answer = answer
    r.report["pr"] = {k: v for k, v in answer.items() if k not in ("state", "head", "sha")}
    return None if r.check_only else _save_record(r, seen=sdlc.closing._seen(answer))


def _record_foreign(r: _RecordPr) -> list[str]:
    """The refusal for a commit on the record's branch that its command didn't push, listed; it also
    sets `r.remote_branch`, the one commit the push's lease names."""
    entry = r.entry or {}
    branch, pushed = entry["branch"], entry.get("pushed")
    r.remote_branch, why = sdlc.closing._remote_tip(r, branch)
    if why:
        return [why]
    sha = r.remote_branch
    if sha in (None, entry.get("commit"), pushed):
        return []
    said, back = sdlc.closing._others_commits(r, branch, sha, pushed)
    return [
        f"{branch} on {r.remote} holds commits {r.of}-commit didn't push, which it never "
        f"overwrites or deletes: {said}. Keep what you want of them on a branch of its own, then "
        f"take them off {r.remote} yourself with `{back}`, and run {r.skill} again"
    ]


def _as_held(r: _RecordPr, paths: list[str], commit: str) -> list[str]:
    """Which of `paths` the checkout holds just as `commit` does, a deleted one included."""
    found = []
    for path in paths:
        here = r.main / path
        disk = sdlc._git(r.main, "hash-object", "--", path) if here.exists() else None
        if disk == sdlc._git(r.main, "rev-parse", "--verify", "-q", f"{commit}:{path}"):
            found.append(path)
    return found


def _second_record(r: _RecordPr) -> str | None:
    """Why this run would start a second record of its kind while one is in flight, or None. What a
    first run that stopped left in the checkout is that one's own, and is put back first."""
    entry = r.entry or {}
    if not r.check_only and not entry.get("cleared"):
        _clear_checkout(r)
        r.paths = [p for p in r.paths if p not in _as_held(r, r.paths, "HEAD")]
    elif not entry.get("cleared"):
        r.paths = [p for p in r.paths if p not in _as_held(r, r.paths, entry["made"])]
    if not r.paths:
        return None
    return (
        f"{r.called} is proposed and hasn't landed, and only one goes at a time, so "
        f"{', '.join(r.paths)} stays uncommitted here. Merge that one and run {r.skill} again, or "
        "close it on GitHub, and what is here can be proposed afresh"
    )


def _record_agreed(r: _RecordPr) -> bool:
    """Whether a yes covers this run: the one just given, by its key, or, for one in flight, the one
    its record keeps."""
    return r.asked == r.key or (not r.fresh and (r.entry or {}).get("approved") == r.key)


def _approved(r: _RecordPr) -> dict:
    """What the record keeps of the yes this run carries: its key, and what it was given on."""
    return {"approved": r.key, **({"terms": r.terms} if r.terms else {})}


def _unagreed(r: _RecordPr) -> int:
    return sdlc.closing._refuse(
        r, f"no yes covers this: `sdlc.py {r.of}-commit --check` words what it does, "
        "and the key it prints goes in --approved")  # fmt: skip


# ------------------------------------------------ making the commit, and making it again


def _tree_with(main: Path, tree: str, texts: dict[str, str | None]) -> tuple[str, str | None]:
    """(`tree` with each of `texts` written at its path, or gone where it is None, why not), in an
    index of its own. A path the tree holds keeps its mode, an executable or a link; a new one is a
    plain file."""
    if not texts:
        return sdlc._git(main, "rev-parse", f"{tree}^{{tree}}") or "", None
    with tempfile.TemporaryDirectory(prefix="sdlc-record-") as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        made = sdlc.closing._git_bytes(main, "read-tree", tree, env=env)
        for path, text in texts.items():
            if made.returncode:
                break
            step = ["update-index", "--force-remove", "--", path]
            if text is not None:
                made = sdlc.closing._git_bytes(
                    main, "hash-object", "-w", "--stdin", data=text.encode("utf-8")
                )
                sha = made.stdout.decode("utf-8").strip()
                held = (
                    sdlc.closing._git_said(main, "ls-files", "--stage", "--", path, env=env) or ""
                )
                mode = held.split(" ", 1)[0] or "100644"
                step = ["update-index", "--add", "--cacheinfo", f"{mode},{sha},{path}"]
            made = made if made.returncode else sdlc.closing._git_bytes(main, *step, env=env)
        made = made if made.returncode else sdlc.closing._git_bytes(main, "write-tree", env=env)
    if made.returncode:
        return "", f"building its files failed: {made.stderr.decode('utf-8', 'replace').strip()}"
    return made.stdout.decode("utf-8").strip(), None


def _commit_tree(
    main: Path, tree: str, parent: str, message: str, env: dict | None = None
) -> tuple[str, str | None]:
    """(the commit of `tree` on `parent`, why not): no branch moves and no hook runs."""
    made = sdlc.closing._git_bytes(main, "commit-tree", tree, "-p", parent, "-F", "-",
                      data=message.encode("utf-8"), env=env)  # fmt: skip
    if made.returncode:
        return "", f"commit failed: {made.stderr.decode('utf-8', 'replace').strip()}"
    return made.stdout.decode("utf-8").strip(), None


def _record_commit(r: _RecordPr, head: str) -> tuple[str, dict[str, str], str | None]:
    """(the commit of what the checkout holds on `head`, the files only it holds, why not), each of
    the paths as a local commit takes it. A retrospective's says what its figures counted to, and,
    on a register on issues, the seeds it filed (`r.seeds`, 590 R10), in the one last paragraph
    git reads as its trailers."""
    texts = r.build()
    with tempfile.TemporaryDirectory(prefix="sdlc-record-") as tmp:
        env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
        add = [["add", "-A", "--", *r.paths]] if r.paths else []  # with no path, it adds them all
        for args in (["read-tree", head], *add, ["write-tree"]):
            made = sdlc.closing._git_bytes(r.main, "--literal-pathspecs", *args, env=env)
            if made.returncode:
                said = made.stderr.decode("utf-8", "replace").strip()
                return "", texts, f"git {args[0]} failed: {said}"
    tree, why = _tree_with(r.main, made.stdout.decode("utf-8").strip(), dict(texts))
    if why:
        return "", texts, why
    counted = f"\n{COUNTED}: {head}\n" if r.of == "retro" else ""
    if counted and r.seeds:
        counted += f"{r.seeds}\n"
    commit, why = _commit_tree(r.main, tree, head, f"{r.subject}\n{counted}")
    return commit, texts, why


def _other_retrospective(r: _RecordPr, base: str) -> str | None:
    """Why a retrospective made on `base` can't be made again on the base branch's tip: another one
    landed in between, over the same window. None too when that tip isn't held here."""
    if r.of != "retro" or not sdlc.closing._held_here(r.main, r.tip):
        return None
    line = sdlc._git(
        r.main, "log", "--first-parent", "--format=%h%x00%an%x00%s", f"{base}..{r.tip}"
    )
    for sha, author, subject in (row.split("\0") for row in (line or "").splitlines()):
        if sdlc.RETRO_RE.match(subject):
            way = (
                f"Close {r.entry['url']} on GitHub, and {r.skill} starts from the merged one; this "
                f"one's text stays at {sdlc.PROPOSED_REF}{r.entry['branch']}"
                if r.entry and not r.fresh
                else f"Bring {r.trunk} up to date and run {r.skill} again, which starts from it; "
                "what this one wrote is still here, uncommitted"
            )
            return f"{subject}, by {author} ({sha}), landed and counted the same window. {way}"
    return None


def _remake_record(r: _RecordPr, commit: str, base: str) -> tuple[str, str | None]:
    """(`commit`, made on `base`, made again on the base branch's tip, why not): its message and
    author date kept, its files by git's own three-way merge, but a retrospective's register by
    entry. Nothing is written but git's objects."""
    main = r.main
    if why := _other_retrospective(r, base):
        return "", why
    if r.remade is not None:
        tree, why = _tree_with(main, r.tip, r.remade())
        return ("", why) if why else _remade_on_tip(r, commit, tree)
    side, register = commit, {}
    if r.of == "retro":
        side, register, why = _replayed_register(r, commit, base)
        if why:
            return "", why
    tree, why = sdlc.closing._replayed(main, side, base, r.tip)
    if why:
        return "", why
    if tree is None:
        made = sdlc.closing._git_bytes(
            main, "merge-tree", "--write-tree", "--name-only", "--no-messages", "-z",
            f"--merge-base={base}", r.tip, side)  # fmt: skip
        named = made.stdout.decode("utf-8", "replace")
        files = sorted({p for p in named.split("\0")[1:] if p})
        return "", _conflicted(r, files)
    tree, why = _tree_with(main, tree, register)
    if why:
        return "", why
    return _remade_on_tip(r, commit, tree)


def _remade_on_tip(r: _RecordPr, commit: str, tree: str) -> tuple[str, str | None]:
    """(`tree` committed on the base branch's tip with `commit`'s message and author, why not), or
    why not when the tip holds all of it already."""
    main = r.main
    if tree == sdlc._git(main, "rev-parse", f"{r.tip}^{{tree}}"):
        way = "" if r.fresh else f": close {r.entry.get('url') or 'its pull request'} on GitHub"
        return "", f"{r.trunk} holds all it changes already, so nothing is left to propose{way}"
    said = sdlc._git(main, "show", "-s", "--format=%an%x00%ae%x00%aI%x00%B", commit) or ""
    name, email, at, message = said.split("\0", 3)
    env = {"GIT_AUTHOR_NAME": name, "GIT_AUTHOR_EMAIL": email, "GIT_AUTHOR_DATE": at}
    return _commit_tree(main, tree, r.tip, message.rstrip("\n") + "\n", env=env)


def _conflicted(r: _RecordPr, files: list[str]) -> str:
    """The refusal for a record that can't be made again on the newer base branch."""
    said = f"what landed on {r.trunk} since changes the same lines of {', '.join(files)}"
    if r.fresh:
        return (f"{said}. Nothing was changed: bring {r.trunk} up to date, settle them here, and "
                f"run {r.skill} again")  # fmt: skip
    ref = f"{sdlc.PROPOSED_REF}{r.entry['branch']}"
    return (f"{said}. Nothing was changed: close {r.entry.get('url') or 'its pull request'} on "
            f"GitHub, and {r.skill} starts afresh from {r.trunk}; this one's text stays at {ref}"
            )  # fmt: skip


def _replayed_register(
    r: _RecordPr, commit: str, base: str
) -> tuple[str, dict[str, str], str | None]:
    """(a commit like `commit` whose register is `base`'s, so git's merge leaves it alone, `{the
    register: its text on the tip}`, why not). A retrospective's register edits are put by entry on
    what the base branch holds now: its new entries appended, one whose id was taken meanwhile under
    the next free one, which the lines it added to its other files then name too (`renumbered`); and
    each `Priority:` and `Theme:` line it changed set where the entry is still there, else reported
    (`rerank_gone`)."""
    main, tip, report = r.main, r.tip, r.report
    reg = f"{sdlc.work_rel(main)}/{sdlc.register_path(sdlc.work_dir(main)).name}"

    def at(ref: str, path: str = reg) -> str | None:
        shown = sdlc.closing._git_bytes(main, "show", f"{ref}:{path}")
        return shown.stdout.decode("utf-8") if shown.returncode == 0 else None

    was, mine, theirs = at(base) or "", at(commit) or "", at(tip) or ""
    old, new, now = _entry_chunks(was), _entry_chunks(mine), _entry_chunks(theirs)
    added = {i: chunk for i, chunk in new.items() if i not in old and now.get(i) != chunk}
    renamed: dict[str, str] = {}
    for i in added:
        # One that landed and left again is taken too: an id is never handed out twice.
        left = sdlc._git(main, "log", "-1", "--format=%h", "-S", f"## [{i}]", f"{base}..{tip}",
                         "--", reg)  # fmt: skip
        if i in now or left:
            day = i.rsplit("-", 1)[0]
            taken = sum(given.rsplit("-", 1)[0] == day for given in renamed)
            renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
    if theirs == was and not renamed:
        return commit, {}, None
    if _outside_entries(mine) != _outside_entries(was):
        return "", {}, _conflicted(r, [reg])

    def renumber(text: str) -> str:
        if not renamed:
            return text
        # One pass, so an id just given is never taken for one to replace.
        olds = rf"(?<![\w-])(?:{'|'.join(map(re.escape, renamed))})(?![\w-])"
        return re.sub(olds, lambda m: renamed[m.group()], text)

    source = "\n".join(renumber(chunk) for chunk in added.values())
    # No added id is on the tip as it stands (one that is was renamed), so each goes at the end.
    tail = theirs.rstrip("\n")
    text = (f"{tail}\n\n{source}" if tail else source) if source else theirs
    before, after = ({e["id"]: e["fields"] for e in sdlc.parse_entries(t)} for t in (was, mine))
    gone = []
    for i, fields in after.items():
        moved = [k for k in sdlc.retro.RERANK_KEYS
                 if i in before and fields.get(k) != before[i].get(k)]  # fmt: skip
        if moved and i not in now:
            gone.append(i)
            continue
        for key in moved:
            text = _with_field(text, i, key, fields.get(key))
    edits: dict[str, str | None] = {reg: at(base)}
    if renamed:
        named = sdlc._git(main, "diff", "--name-only", "--no-renames", "-z", base, commit) or ""
        for path in (p for p in named.split("\0") if p and p != reg):
            if (whole := at(commit, path)) is not None:
                edits[path] = _in_added_lines(at(base, path) or "", whole, renumber)
        report["renumbered"] = renamed
    if gone:
        report["rerank_gone"] = gone
    tree, why = _tree_with(main, commit, edits)
    side, why = ("", why) if why else _commit_tree(main, tree, base, r.subject or "a record")
    return side, {reg: text}, why


def _spans(lines: list[str]) -> dict[str, tuple[int, int]]:
    """Each entry's lines by its id, the last of an id used twice."""
    return {i: (start, end) for i, start, end in sdlc._entry_spans(lines)}


def _entry_chunks(text: str) -> dict[str, str]:
    """Each entry of a register's `text`, by id, whole and ending in one newline."""
    lines = text.splitlines(keepends=True)
    return {i: "".join(lines[s:e]).rstrip("\n") + "\n"
            for i, (s, e) in _spans(lines).items()}  # fmt: skip


def _outside_entries(text: str) -> list[str]:
    """A register's lines that are no entry's, blank ones left out."""
    lines = text.splitlines()
    held = {n for s, e in _spans(lines).values() for n in range(s, e)}
    return [line for n, line in enumerate(lines) if n not in held and line.strip()]


def _with_field(text: str, entry: str, key: str, value: str | None) -> str:
    """A register's `text` with `entry`'s `key:` line set to `value`: in place, after its other key
    lines when it has none, or taken out for None."""
    lines = text.splitlines(keepends=True)
    start, end = _spans(lines)[entry]
    line = [f"{key}: {value}\n"] if value is not None else []
    at = next((n for n in range(start + 1, end) if lines[n].strip().startswith(f"{key}:")), None)
    if at is not None:
        return "".join([*lines[:at], *line, *lines[at + 1 :]])
    last = max(n for n in range(start, end) if lines[n].strip())
    lines[last] = lines[last].rstrip("\n") + "\n"
    gap = [] if last > start and sdlc.BODY_RE.match(lines[last].strip()) else ["\n"]
    return "".join([*lines[: last + 1], *(gap if line else []), *line, *lines[last + 1 :]])


def _in_added_lines(before: str, after: str, change: Callable[[str], str]) -> str:
    """`after` with `change` made to the lines `before` lacks, and no other."""
    old, new = before.splitlines(keepends=True), after.splitlines(keepends=True)
    out = []
    for tag, _, _, s, e in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        out += new[s:e] if tag == "equal" else [change(line) for line in new[s:e]]
    return "".join(out)


# ------------------------------------------------ proposing a record, and bringing it up to date


def _propose_record(r: _RecordPr, unfit: list[str]) -> int:
    """Commit what the skill wrote on a branch of its own and open its pull request. When the
    remote's base branch is ahead, the commit is made again on it first, so nothing is put back
    unless all of it can be proposed. A closed one before it keeps its ref, and its branch goes when
    nobody else pushed there."""
    main, report, before = r.main, r.report, r.entry
    if before and not r.paths and not r.check_only:
        _forget_record(r, keep=True)
        return sdlc.closing._emit(report, 0)
    head = sdlc._git(main, "rev-parse", "HEAD") or ""
    ahead = sdlc.closing._local_ahead(r)
    refusals = [*unfit, *ahead]
    if why := sdlc.closing._no_rebase_merge(r):
        refusals.append(why)
    if not ahead and (why := _other_retrospective(r, head)):
        refusals.append(why)
    if not ahead and r.tip != head:
        report["behind"] = (f"{r.trunk} is behind {r.remote}'s: `git pull --ff-only {r.remote} "
                            f"{r.trunk}` brings it up to date")  # fmt: skip
    if r.check_only or refusals:
        report["refusals"] += refusals
        names = ["commit", "files put back", "push branch", "pull request"]
        return _ask_record(r, names) if r.check_only else sdlc.closing._emit(report, 1)
    if not _record_agreed(r):
        return _unagreed(r)
    if r.before is not None and (why := r.before()):
        return sdlc.closing._refuse(r, why)
    made, texts, why = _record_commit(r, head)
    commit, why = (made, why) if why or r.tip == head else _remake_record(r, made, head)
    if why:
        return sdlc.closing._refuse(r, why)
    if before:
        _drop_record_branch(r)
    r.entry = None
    day = [r.subject.removeprefix(sdlc.RETRO_PREFIX)] if r.of == "retro" else []
    kept = _save_record(
        r, branch="-".join(["sdlc", r.of, *day, made[:7]]), subject=r.subject, base=r.tip,
        commit=commit, made=made, paths=r.paths, files=sorted({*r.paths, *texts}),
        drafts=r.drafts, cleared=False, number=None, url=None, pushed=None, told=None, text=None,
        seen={}, **_approved(r),
    )  # fmt: skip
    if kept:
        return sdlc.closing._refuse(r, kept)
    report["done"].append("commit")
    if why := _clear_checkout(r):
        return sdlc.closing._refuse(r, why)
    r.remote_branch = None
    return _push_record(r)


def _keep_record(r: _RecordPr) -> str | None:
    """Have the record's ref name its commit: why not, or None."""
    ref, commit = sdlc.PROPOSED_REF + r.entry["branch"], r.entry["commit"]
    if sdlc._git(r.main, "rev-parse", "--verify", "-q", ref) == commit:
        return None
    return sdlc._git_err(r.main, "update-ref", ref, commit)


def _clear_checkout(r: _RecordPr) -> str | None:
    """Put the checkout back as `HEAD` has it for each file the commit holds, and remove the drafts
    read into it, once its ref and its record keep it: why not, or None. A file edited since the
    commit was made is left, and said (`left`)."""
    main, entry = r.main, r.entry
    if err := _keep_record(r):
        return f"{sdlc.PROPOSED_REF}{entry['branch']} couldn't be set: {err}. Nothing was put back"
    with sdlc.closing._main_lock(main):
        paths = _as_held(r, entry["paths"], entry["made"])
        if paths:
            sdlc._git(main, "--literal-pathspecs", "reset", "-q", "--", *paths)
            listed = sdlc._git(main, "--literal-pathspecs", "ls-tree", "-r", "--name-only", "-z",
                               "HEAD", "--", *paths)  # fmt: skip
            known = [p for p in (listed or "").split("\0") if p]
            if known and (err := sdlc._git_err(
                main, "--literal-pathspecs", "checkout", "-q", "HEAD", "--", *known
            )):  # fmt: skip
                return f"the files couldn't be put back: {err}"
            for path in set(paths) - set(known):
                (main / path).unlink(missing_ok=True)
        for path in entry["drafts"]:
            (main / path).unlink(missing_ok=True)
    if left := [p for p in entry["paths"] if p not in _as_held(r, entry["paths"], "HEAD")]:
        r.report["left"] = left
    r.report["done"].append("files put back")
    return _save_record(r, cleared=True)


def _refresh_record(r: _RecordPr) -> int:
    """Go on with a record that stopped or fell behind: its commit made again when the base branch
    moved, then pushed with its lease, then its pull request told."""
    entry, report = r.entry, r.report
    moved = r.tip != entry["base"]
    report["refusals"] += [*sdlc.closing._local_ahead(r), *_record_foreign(r)]
    if why := sdlc.closing._no_rebase_merge(r):
        report["refusals"].append(why)
    if moved and (why := _other_retrospective(r, entry["base"])):
        report["refusals"].append(why)
    if r.check_only:
        return _ask_record(r, [*(["commit"] if moved else []), "push branch", "pull request"])
    if report["refusals"]:
        return sdlc.closing._emit(report, 1)
    if not _record_agreed(r):
        return _unagreed(r)
    if moved and r.before is not None and (why := r.before()):
        return sdlc.closing._refuse(r, why)
    if moved:
        commit, why = _remake_record(r, entry["commit"], entry["base"])
        why = why or _save_record(r, commit=commit, base=r.tip)
        if why:
            return sdlc.closing._refuse(r, why)
        report["done"].append("commit")
    if err := _keep_record(r):
        return sdlc.closing._refuse(r, f"its commit couldn't be kept: {err}")
    return _push_record(r)


def _push_record(r: _RecordPr) -> int:
    """Push the record's commit to its branch, unless it is there, and tell the pull request."""
    commit, branch = r.entry["commit"], r.entry["branch"]
    if r.remote_branch != commit:
        if err := sdlc.closing._push_change(
            r.main, r.remote, branch, commit, r.remote_branch, r.trunk
        ):
            return sdlc.closing._refuse(
                r, f"pushing {branch} failed: {err}. Nothing is lost: run {r.skill} "
                "again once the cause is fixed", *_record_foreign(r))  # fmt: skip
        r.report["done"].append("push branch")
    if err := _save_record(r, pushed=commit, **_approved(r)):
        return sdlc.closing._refuse(r, err)
    return _tell_record(r)


def _tell_record(r: _RecordPr) -> int:
    """Open or update the pull request for the commit just pushed, and record it. Its text is sent
    only when it changed, so a person's own edit of it stays."""
    entry, report = r.entry, r.report
    body = _record_text(r)
    text = hashlib.sha256(body.encode("utf-8")).hexdigest()[:16]
    fresh = entry.get("text") != text
    said = sdlc.tracker(r.main, r.cfg).propose({
        "branch": entry["branch"], "base": r.trunk, "sha": entry["commit"],
        "title": entry["subject"] if fresh else None, "body": body if fresh else None,
    })  # fmt: skip
    if said["error"]:
        return sdlc.closing._refuse(
            r, f"{entry['branch']} is pushed, but its pull request isn't up to date: "
            f"{said['error']}. Nothing is lost: run {r.skill} again")  # fmt: skip
    pr = {k: said[k] for k in ("number", "url", "auto_merge", "why")}
    seen = {"state": "open", "head": entry["commit"], "sha": None, **pr}
    if err := _save_record(r, number=pr["number"], url=pr["url"], told=entry["commit"], text=text,
                           seen=sdlc.closing._seen(seen)):  # fmt: skip
        return sdlc.closing._refuse(r, err)
    report["done"].append("pull request")
    r.stands = sdlc.run_records.record_state(r.entry, "open", False)
    report.update(state=r.stands, pr={**report.get("pr", {}), **pr})
    return _said_record(r)


def _record_text(r: _RecordPr) -> str:
    """The pull request's text, from the commit it proposes: how to merge it, then a retrospective's
    report, a setup's files or what a register move does, no closing keyword in any left live."""
    entry, main = r.entry, r.main
    if r.of == "retro":
        day = date.fromisoformat(entry["subject"].removeprefix(sdlc.RETRO_PREFIX))
        where = sdlc.retro.report_rel(day)
        prose = sdlc.closing._git_said(main, "show", f"{entry['commit']}:{where}") or ""
        folder = where.rsplit("/", 1)[0]
        lost = "the next retrospective wouldn't start from it"
    elif r.of == "register":
        prose = (
            "It moves the register to GitHub issues, where every entry it held is already, each "
            'under its own id: it sets `[register] backend = "issues"` and removes the file.\n\n'
            "It changes:\n\n" + "".join(f"- `{p}`\n" for p in entry["files"])
        )
        folder, lost = sdlc.HOST_DIR, "its subject no longer says the register moved"
    else:
        prose = "It changes:\n\n" + "".join(f"- `{p}`\n" for p in entry["files"])
        folder, lost = sdlc.HOST_DIR, "the next retrospective would read it as made by hand"
    mirror = sdlc.tracker(main, r.cfg)
    prose = mirror.defused(prose) if hasattr(mirror, "defused") else prose
    how = f"Merge it with *Rebase and merge*: after a squash or a merge commit, {lost}."
    return sdlc.closing._fitted(f"{how}\n\n{prose}", folder)


def _said_record(r: _RecordPr) -> int:
    """Report a record that waits: what moves it on, GitHub by itself or a person."""
    if r.report["pr"].get("auto_merge"):
        how = "GitHub merges it once the repo's rules pass"
    else:
        how = f"auto-merge is off: once it is approved and its checks pass, {sdlc.BY_HAND_MERGE}"
    r.report["then"] = f"{how}; then {r.skill} brings it into {r.trunk} here"
    return sdlc.closing._emit(r.report, 0)


def _wait_record(r: _RecordPr) -> int:
    """Say how the pull request stands: nothing here waits on the command, so nothing is made."""
    if why := _record_foreign(r):
        return sdlc.closing._refuse(r, *why)
    if r.check_only:
        r.report["then"] = f"{r.called} waits on review: {r.skill} again once it has merged"
        return _ask_record(r, [])
    if not _record_agreed(r):
        return _unagreed(r)
    if err := _save_record(r, **_approved(r)):
        return sdlc.closing._refuse(r, err)
    return _said_record(r)


# ------------------------------------------------ once a record has merged


def _finish_record(r: _RecordPr) -> int:
    """Finish the record GitHub has merged: bring the base branch here to the remote's, delete the
    record's branch there unless GitHub did, and forget the record. It makes no commit. One merged
    in another shape is finished all the same, and said (`uncounted`)."""
    main, entry, report, sha = r.main, r.entry, r.report, r.answer["sha"]
    report["refusals"] += sdlc.closing._local_ahead(r)
    held = sdlc.closing._held_here(main, sha)
    if not held and not r.check_only:
        report["refusals"].append(f"GitHub says #{entry['number']} merged as {sha}, which "
                                  f"{r.remote}'s {r.trunk} doesn't hold")  # fmt: skip
    if held and (why := _record_uncounted(r)):
        report["uncounted"] = why
    if r.check_only:
        return _ask_record(r, ["fast-forward", "delete branch"])
    if report["refusals"]:
        return sdlc.closing._emit(report, 1)
    if not _record_agreed(r):
        return _unagreed(r)
    if err := sdlc.closing._move_base(r):
        return sdlc.closing._refuse(r, f"fast-forward failed: {err}")
    report["done"].append("fast-forward")
    if not entry.get("cleared"):
        _clear_checkout(r)
    _drop_record_branch(r)
    _forget_record(r)
    report["sha"] = sdlc._git(main, "rev-parse", "--short", sha)
    return sdlc.closing._emit(report, 0)


def _record_uncounted(r: _RecordPr) -> str | None:
    """What won't be counted of a record that didn't merge as a commit of its own on the base
    branch's line, under its own subject, or None."""
    main, entry, sha = r.main, r.entry, r.answer["sha"]
    subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
    parents = (sdlc._git(main, "rev-list", "--parents", "-n", "1", sha) or "").split()[1:]
    line = sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{r.tip}") or ""
    if subject == entry["subject"] and len(parents) == 1 and sha in line:
        return None
    lost = (
        "no retrospective finds it: the next one starts from the one before, and scores none of "
        "what this one planned"
        if r.of == "retro"
        else "the register moved all the same, under another subject"
        if r.of == "register"
        else "the next retrospective reads it as made by hand, not as setup's"
    )
    return (
        f"#{entry['number']} merged as {subject!r} ({sha[:10]}), not {entry['subject']!r}: {lost}"
    )


def _drop_record_branch(r: _RecordPr) -> None:
    """Delete the record's branch on the remote, unless GitHub did: with a lease naming the commit
    its command pushed, so a commit anyone else pushed there is left and said."""
    branch = r.entry["branch"]
    if why := _record_foreign(r):
        r.report["branch_left"] = why[0]
    elif r.remote_branch:
        if err := sdlc.closing._push_change(r.main, r.remote, branch, "", r.remote_branch, r.trunk):
            r.report["branch_left"] = f"{branch} couldn't be deleted from {r.remote}: {err}"
        else:
            r.report["done"].append("delete branch")


def _save_record(r: _RecordPr, **more) -> str | None:
    """Set the record, `r.entry` with `more` laid on, beside any of the other kind: why not, or
    None. Under `_main_lock()`, by temp file and replace, so no reader sees half of it."""
    common = sdlc.git_common_dir(r.main)
    r.entry = {**(r.entry or {}), **more}
    if common is None:
        return "no git common dir to keep the record in"
    try:
        with sdlc.closing._main_lock(r.main):
            data = {**sdlc.record_proposals(r.main), r.of: r.entry}
            sdlc._replace_json(common, common / sdlc.RECORDS, data)
    except OSError as e:
        return f"the record couldn't be written: {e}"
    return None


def _forget_record(r: _RecordPr, keep: bool = False) -> None:
    """Take the record out of `sdlc.RECORDS`, its file with the last one, and its ref: a failure is
    said, never refused, since the record is over. With `keep`, one that never merged keeps its ref,
    the one place left that holds it."""
    common, ref = sdlc.git_common_dir(r.main), sdlc.PROPOSED_REF + r.entry["branch"]
    try:
        with sdlc.closing._main_lock(r.main):
            data = {k: v for k, v in sdlc.record_proposals(r.main).items() if k != r.of}
            if data:
                sdlc._replace_json(common, common / sdlc.RECORDS, data)
            elif common:
                (common / sdlc.RECORDS).unlink(missing_ok=True)
    except OSError as e:
        r.report["proposal_left"] = f"its record couldn't be removed: {e}"
    if keep:
        r.report["kept"] = ref
    elif sdlc._git(r.main, "rev-parse", "--verify", "-q", ref):
        sdlc._git(r.main, "update-ref", "-d", ref)


def _leave_record(r: _RecordPr, report: dict) -> None:
    """End a record whose pull request was closed unmerged, now that a local commit was made in its
    place, in that commit's `report`: its ref stays, and so does its branch, which no yes named."""
    r.report = report
    if not _record_foreign(r) and r.remote_branch:
        branch = r.entry["branch"]
        report["branch_left"] = (
            f"{branch} is still on {r.remote}. Remove it with `git push "
            f"--force-with-lease={branch}:{r.remote_branch} {r.remote} :refs/heads/{branch}`"
        )
    _forget_record(r, keep=True)


# ------------------------------------------------ a record's question


def _record_clause(r: _RecordPr) -> str:
    """What the question of a new record says its yes does, after the files are written, word for
    word: this run's part, then what a later run does without asking again."""
    base, remote, entry = r.trunk, r.remote, r.entry
    day = f"{r.subject.removeprefix(sdlc.RETRO_PREFIX)}-" if r.of == "retro" else ""
    before = "" if not entry else (
        f"delete {entry['branch']} from {remote} unless somebody else pushed to it, which "
        f"#{entry['number']}, closed without merging, left there (its text stays at "
        f"{sdlc.PROPOSED_REF}{entry['branch']}), then "
    )  # fmt: skip
    return (
        f'{before}commit them as "{r.subject}" on a branch of its own, push it to {remote} as '
        f"sdlc-{r.of}-{day}<its commit>, open a pull request into {base}, which GitHub merges by "
        f"rebase once its rules pass, and put the files here back as {base} has them until then; a "
        f"later {r.skill} does the rest without asking: {_record_later(r)}"
    )


def _record_later(r: _RecordPr) -> str:
    base, remote = r.trunk, r.remote
    return (
        f"while it waits, if {base} moved, make that commit again on it and push it to that branch "
        f"with a lease; once merged, fast-forward {base} to {remote}'s and delete that branch from "
        f"{remote}"
    )


def _record_question(r: _RecordPr) -> str:
    """The question for this run, whole: what the run does, and what a later one does unasked."""
    if r.fresh:
        return f"{r.subject}: {_record_clause(r)}? (yes / no)"
    entry, base, remote = r.entry, r.trunk, r.remote
    pr = f"#{entry['number']}" if entry.get("number") else "its pull request, not open yet"
    if r.stands in r.table["finishes"]:
        return (f"Finish {entry['subject']}, merged as {pr}: fast-forward {base} to {remote}'s and "
                f"delete {entry['branch']} from {remote}? (yes / no)")  # fmt: skip
    return (f"Go on with {entry['subject']} ({pr}), from {entry['branch']} on {remote} into "
            f"{base}: {_record_later(r)}? (yes / no)")  # fmt: skip


def _ask_record(r: _RecordPr, names: list[str]) -> int:
    """`--check`'s end: the steps the run would take, `names`, and its question, whether it needs
    asking (`asks`) and what its yes is shown (`preview`); for a new one, the clause its skill's own
    question takes (`commits`), whether its files are written yet or not."""
    report = r.report
    report["skipped"] = [f"{name} (--check)" for name in names]
    report.update(asks=not _record_agreed(r), question=None, preview=None, approves=None)
    if r.of == "retro":
        _say_others(r)
    if report["refusals"]:
        return sdlc.closing._emit(report, 1)
    if report["asks"]:
        if r.fresh:
            report["commits"] = _record_clause(r)
            lines = [f"Commit: {r.subject}", *(f"File: {p}" for p in r.paths)]
        else:
            lines = [r.entry["url"] or r.entry["branch"], *(f"File: {p}" for p in r.entry["files"])]
        question, preview = _record_question(r), sdlc._preview_cut("\n".join(lines), None)
        if r.shown is not None:
            question, preview = r.shown(question, preview)
        report.update(question=question, approves=r.key, preview=preview)
    return sdlc.closing._emit(report, 0)


def _say_others(r: _RecordPr) -> None:
    """Each open pull request holding a teammate's retrospective, under `others`: it bounds no
    window until it merges. One that couldn't be listed is said (`others_unread`)."""
    found = sdlc.tracker(r.main, r.cfg)
    if not hasattr(found, "open_proposals"):
        return
    listed = found.open_proposals(r.trunk, OTHERS_LISTED, OTHERS_TIMEOUT)
    ours = (r.entry or {}).get("branch")
    r.report["others"] = [
        {"number": p["number"], "url": p["url"], "title": p["title"]}
        for p in listed["open"]
        if str(p["branch"]).startswith("sdlc-retro-") and p["branch"] != ours
    ]
    if listed["why"]:
        r.report["others_unread"] = listed["why"]


# How many open pull requests `_say_others()` looks through, and for how long.
OTHERS_LISTED = 50
OTHERS_TIMEOUT = 20.0
