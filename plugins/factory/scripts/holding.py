"""holding — what a factory build waits on, and the hold, apart from `factory.py` (338).

`start` reads a change's (or a seed draft's) `depends_on:` against the open changes and the base
branch's `Close` commits, and proposes the open changes whose diffs touch a path its intent or
spec names, each with its overlap's measure (302): how many lines it adds and removes, whether the
edit is layout only, and which of the symbols the texts name its hunks reach (`waits_on()`, the
overlap measure under it). A wait holds, and the question puts the hold first, only for
`depends_on` or a path git couldn't read (460). Every overlap, the same code (a named symbol the
open change's diff reaches, never a rewrap) included, is measured, shown, and left to the landing
train, and the question recommends `yes` for it (650): a resolve takes minutes, a hold hours. It
says when an overlap is in the same code, so the person can still choose the hold, which then
waits on the overlaps in the same code alone, or on every overlap when none is. The full rule is
`waits_on()`'s docstring, where the build skill and the factory README point.

After the person's yes, `hold` records it: the change's `depends_on:` set to what it waits on, and
`runs/held.md`, its lines `HELD:` (the ids), `SINCE:` (a UTC stamp), `KINDS:` (each id's kind,
`dependency` or `overlap`, 650; a record from before has none) and, for a hold whose answer
approved the run (303), `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`), `RUN:` (the
digest of the run `start` showed, `run_digest()`) and `SEEN:` (every overlap the yes saw beside
what it holds on, which a release never reads as a new wait). The records ledger vouches for an
approving hold before it is written. A hold stands only where no builder has started (`HOLDS`),
never under autopilot.

`hold --release` spends an approving hold on the one run it approved, adding `RELEASED:`, vouched
before it is written, only when `release_state()` says it starts: the record vouched and unspent,
every id it waits on closed, no wait that holds (`depends_on`, or an unread path) the yes didn't
weigh, the run as it stands the one approved, and the change still where a hold stands, with no
restart, upgrade or reask; a new overlap is shown and stops nothing. `hold --wait` writes
nothing: it reads what the hold waits on every `HOLD_POLL` seconds, for at most `HOLD_WAIT`
seconds, then prints `start`'s reading of the release. `start` spends the yes of an approving hold
that doesn't start before the question a stop asks, so the answer to that question wins, but never
for a hold whose only reason is that it still waits on its changes, the hold's own condition,
whose yes still stands (`factory.only_waiting()`, 421). A change being landed still holds:
`dep_states()` reads it waiting while its worktree is mid-rebase, or while the train under way
holds it (599).

The line between here and `factory.py` is a rule `tests/test_modules.py` holds: a function lives
here when it is one of the hold's named entries or only code here calls it; anything `factory.py`
or another of its modules also calls stays there. So `factory.py` keeps every constant, regex and
path this code reads but the hold record's own names and readers, which are `run_records.py`'s
(`HELD` and its regexes, `held()`, `held_approves()`, `held_kinds()`), read as
`factory.run_records.<name>`, `depends_ids()`, which the gate queue and the seed path read too,
and the `hold` command's adapter in its registry.

`factory.py` loads this file by path and binds `factory` here to a live view of its own names right
after, as it does `parking.py` (the factory never imports `sdlc.py`, and neither does this file).
Every name this code shares with the rest of the script is read as `factory.<name>` when it runs,
so a test's stand-in on the loaded `factory` module (its `HOLD_WAIT`, its `_start_out`) reaches it;
`factory.py` calls `holding.<name>`, its modules `factory.holding.<name>`, and the tests
`factory.holding.<name>`. `factory` is unbound while this file loads, so nothing evaluated at load
may read it.
"""

from __future__ import annotations

import keyword
import re
import time
from pathlib import Path

factory = None


def _measure_text(o: dict) -> str:
    """One shared path's measure, as `wait_text()` words it."""
    if o["unread"]:
        return f"{o['path']} unread"
    if o["layout_only"]:
        kind = "layout only"
    elif o["touched"]:
        kind = f"same code: {factory._listed(o['touched'])}"
    elif o["named"]:
        kind = f"names {factory._listed(o['named'])}, untouched"
    else:
        kind = "mentioned only"
    sensitive = "; sensitive" if o["sensitive"] else ""
    return f"{o['path']} +{o['added']} -{o['removed']} of {o['lines']} lines, {kind}{sensitive}"


def wait_text(w: dict) -> str:
    """A wait as the question and preview show it (302 R7): its `why`, then each shared path's
    measure, `+<added> -<removed> of <lines> lines` and whether it is the same code, layout only,
    mentioned only or names symbols the open change leaves untouched, `; sensitive` where the base
    branch's `[review] sensitive` names it; `why` alone with no `overlap`."""
    if not w.get("overlap"):
        return w["why"]
    return f"{w['why']}: " + " | ".join(_measure_text(o) for o in w["overlap"])


def same_code(wait: dict) -> list[str]:
    """The symbols a wait's overlap reaches in the same code (460 R4): the sorted union of
    `touched` over its shared paths that are neither `layout_only` nor `unread`; `[]` for none."""
    return sorted({
        name for o in wait.get("overlap") or [] if not (o["layout_only"] or o["unread"])
        for name in o["touched"]
    })  # fmt: skip


def _overlaps(ws: list[dict], closed: bool) -> str:
    """The waits that don't hold, as `held_question()` names them: each with `wait_text()`, then
    whether it is the same code, `in the same code as <change>'s <symbols>` (460 R4), or `not in
    the same code`; `closed` adds `not yet closed`, as the question with no hold first says it."""

    def listed(group: list[dict]) -> str:
        return factory._listed([f"{w['change']} ({wait_text(w)})" for w in group])

    same = [w for w in ws if same_code(w)]
    other = [w for w in ws if not same_code(w)]
    yet = ", not yet closed" if closed else ""
    if not same:
        return f"{listed(other)}{yet}, {'but ' if closed else ''}not in the same code"
    code = "in the same code as " + factory._listed(
        [f"{w['change']}'s {factory._listed(same_code(w))}" for w in same]
    )
    if not other:
        return f"{listed(same)}{yet}, {code}"
    tail = ", none yet closed" if closed else ""
    return f"{listed(same)}, {code}, and {listed(other)}, not in the same code{tail}"


def wait_lines(waits: list[dict] | None) -> list[str]:
    """A held question's preview opens with one `Waits on:` line for each change it waits on."""
    return [f"Waits on: {w['change']} ({wait_text(w)})" for w in waits or []]


def _recommended(ws: list[dict]) -> str:
    """The overlap question's recommendation and its reason, in one sentence (592): `yes` for
    any overlap, the same code included (650 R1), naming every open change in `ws`."""
    shared = factory._listed([w["change"] for w in ws])
    return (
        f"Recommended: yes, since the landing train absorbs the overlap with {shared}: a resolve "
        "takes minutes, a hold hours."
    )


def held_question(
    question: str, waits: list[dict], who: str, seed: bool, spec_on_release: bool = False,
    run: str | None = None,
) -> tuple[str, dict]:  # fmt: skip
    """`question` with the hold, and the `hold` its yes runs: `on`, the numbers it waits on, in
    order; `answer`, `yes, build once <on> land` (`yes, draft the spec once <on> land` with
    `spec_on_release`), the hold that approves the run (303 R1); `plain`, `hold until <on> land,
    then ask me`, the hold that approves nothing and asks again; `typed`, each answer the dialog
    leaves out, still taken when typed, `plain` last; `first`, whether a wait holds;
    `recommended`, with overlaps alone, `yes`, the answer offered first (592, 650 R1);
    `approves`, `build` or `spec`; and `run`, the digest of the run it approves (`run_digest()`),
    which `hold --run` checks.

    With any wait that holds (460 R1: `depends_on`, or a path git couldn't read), the hold is
    first (291 R3),
    on the holding waits alone: the question opens by naming each, worded by `wait_text()`, saying
    the hold sets `depends_on:` and, once they have all closed, starts this run (or only the
    spec-writer, whose draft is still asked) with no second question, stopping to ask instead when
    `fresh` can't bring it up to date, the base branch's factory config or gate changed, or a wait
    was dropped (and, for a seed, that it still opens the change); it names any other wait as an
    overlap the landing train absorbs, then asks `question` as it was, its answers after the
    hold's and `yes` first, cut to four. With `spec_on_release` (a Tier 2 seed with no spec draft,
    294 R9) the hold opens the change with no spec, and its answers are the hold's, `draft the
    spec now`, `edit the intent` and `change the tier`, with no plain `yes`. With none that holds
    (302 R9), `first` is false and the overlap holds nothing unless the hold is chosen (592): the
    question names each overlap, says the train absorbs it or `answer` holds instead, and gives
    the recommendation (`_recommended()`), `yes` whatever the overlap (650 R1), then asks
    `question` with `yes` then `answer`, the rest after them, cut to four. That hold waits only
    on the overlaps in the same code (`same_code()`) when any is, on every one when none is (650
    R3); the question names them all. Either way an overlap that doesn't hold is named in the
    same code as the open change's symbols it reaches (`same_code()`, 460 R4), or not in the same
    code (`_overlaps()`)."""
    body, _, answers = question.rpartition(" (")
    holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
    first = bool(holding)
    held_on = holding or [w for w in waits if same_code(w)] or waits
    on = [factory.DIR_RE.match(w["change"]).group(1) for w in held_on]
    approves = "spec" if spec_on_release else "build"
    verb = "draft the spec" if spec_on_release else "build"
    answer = f"yes, {verb} once {factory._listed(on)} land"
    plain_hold = f"hold until {factory._listed(on)} land, then ask me"
    plain = answers.rstrip(")").split(" / ")
    rest = [a for a in plain if a != "yes"]
    recommended = "hold" if first else "yes"
    if spec_on_release:
        shown = [answer, "draft the spec now", "edit the intent", "change the tier"]
    elif recommended == "hold":
        shown = [answer, "yes", *rest]
    else:
        shown = ["yes", answer, *rest]
    items = factory._listed([f"{w['change']} ({wait_text(w)})" for w in held_on])
    if spec_on_release:
        opens = (
            "still opens the change (its number, worktree, issue and setup) with no spec, held "
            "at stage: plan, its spec drafted when the hold is released, "
        )
    elif seed:
        opens = (
            "still opens the change (its number, worktree, issue and setup, and a Tier 2's spec), "
        )
    else:
        opens = ""
    what = (
        "only the spec-writer, whose draft is still shown and asked,"
        if spec_on_release
        else "this run"
    )
    sets = (
        f"the hold {opens}sets {factory._listed(on)} on its depends_on:; once they have all "
        f"closed, this answer starts {what} with no second question; it stops and asks instead "
        "if fresh can't bring the change up to date, if the base branch's factory config or gate "
        "has changed, or if a change it waits on was dropped."
    )
    hold = {"on": on, "answer": answer, "plain": plain_hold, "first": first,
            "approves": approves, "run": run}  # fmt: skip
    if not first:
        clause = (
            f"{who} overlaps {_overlaps(waits, closed=True)}: the landing train absorbs that, "
            f"or `{answer}` holds it instead: {sets} {_recommended(waits)}"
        )
        hold["recommended"] = recommended
        hold["typed"] = [*shown[4:], plain_hold]
        return f"{clause} {body} ({' / '.join(shown[:4])})", hold
    clause = f"{who} waits on {items}, not yet closed: {sets}"
    if rest := [w for w in waits if w not in holding]:
        clause += (
            f" It also overlaps {_overlaps(rest, closed=False)}: the landing train absorbs that."
        )
    hold["typed"] = [*shown[4:], plain_hold]
    return f"{clause} Or {body[:1].lower()}{body[1:]} ({' / '.join(shown[:4])})", hold


def held_lines(waits: list[dict], hold: dict) -> list[str]:
    """The hold's `⚠ ` lines for the short question (499 R4), from what `held_question()` reads:
    each wait that holds, by `wait_text()`, and that `hold.answer` starts the run (or drafts the
    spec, for `hold.approves` `spec`) once they all close; then each overlap, in the same code as
    the open change's symbols (`same_code()`) or not in the same code, absorbed by the train, and,
    with overlaps alone, that `hold.answer` holds instead, with the recommendation (592)."""
    spec_on_release = hold["approves"] == "spec"
    holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
    lines = [f"Waits on {w['change']} ({wait_text(w)}), not yet closed." for w in holding]
    if holding:
        what = (
            "drafts the spec once they all close, its draft still asked"
            if spec_on_release
            else "starts this run once they all close, with no second question"
        )
        lines.append(f"`{hold['answer']}` sets depends_on: and {what}.")
    for w in (w for w in waits if w not in holding):
        code = same_code(w)
        where = (
            f"in the same code as {w['change']}'s {factory._listed(code)}"
            if code
            else "not in the same code"
        )
        lines.append(
            f"Overlaps {w['change']} ({wait_text(w)}), {where}: the landing train absorbs it."
        )
    if not holding:
        lines.append(
            f"Or `{hold['answer']}` sets depends_on: and starts this run once they all close, "
            f"with no second question. {_recommended(waits)}"
        )
    return lines


def held_record(folder: Path) -> dict | None:
    """`runs/held.md` read whole (303): `on`, the ids it waits on; `since`; `approves`, `build`,
    `spec` or None for a plain hold; `run`, the approved run's digest; `seen`, the ids of the
    overlaps the yes saw beside them (`SEEN:`, empty without one); `released`, the stamp
    `hold --release` wrote, or None; `kinds`, each id's kind (`held_kinds()`, 650), None for a
    record from before; and `text`. None without a record with a `HELD:` line."""
    try:
        text = (folder / factory.run_records.HELD).read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None
    on = factory.run_records.held(folder)
    if on is None:
        return None
    found: dict = {"on": on, "text": text}
    for key, regex in (("since", factory.run_records.SINCE_RE),
                       ("approves", factory.run_records.APPROVES_RE), ("run", factory.RUN_RE),
                       ("released", factory.run_records.RELEASED_RE)):  # fmt: skip
        found[key] = next((m.group(1) for m in map(regex.match, text.splitlines()) if m), None)
    seen = next((m.group(1) for m in map(factory.SEEN_RE.match, text.splitlines()) if m), "")
    found["seen"] = [i.strip() for i in seen.split(",") if i.strip()]
    found["kinds"] = factory.run_records.held_kinds(folder)
    return found


def _change_trees(root: Path) -> dict[str, dict]:
    """Each change with a worktree of its own, by name: its `tree`, `stage` and `depends_on`. A
    checkout with no branch out counts as the branch a rebase under way in it is rebasing
    (`current_branch()`), as a train's `stack` or `resolve` leaves it until it ends (599)."""
    found: dict[str, dict] = {}
    out = dict(factory.worktrees(root))
    trees = [(p, out.get(p) or factory.current_branch(p)) for p in factory._all_checkouts(root)]
    for path, branch in trees:
        intent = path / factory.work_rel(path) / branch / "intent.md"
        if not factory.DIR_RE.match(branch) or not intent.is_file():
            continue
        text = intent.read_text(encoding="utf-8")
        found[branch] = {"tree": path, "stage": factory.run_records.frontmatter(text).get("stage"),
                         "depends_on": factory.depends_ids(text)}  # fmt: skip
    return found


def _being_landed(root: Path) -> list[str]:
    """The changes the landing train under way still holds, in its order: each `member_state()`
    reads `live` or `proposed`, neither landed nor ejected (599). Empty with no train."""
    train = factory.read_train(root)
    if train is None:
        return []
    return [n for n in train["order"] if isinstance(n, str)
            and isinstance(train["changes"].get(n), dict)
            and factory.run_records.member_state(train, n) in ("live", "proposed")]  # fmt: skip


def dep_states(
    root: Path, base: str, ids: list[str], me: str | None = None
) -> list[tuple[str, str, str | None]]:
    """Each id as `(id, state, change)`: `waits` on an open change (a worktree's, mid-rebase
    included, not dropped) with no `Close` commit on the base branch's first-parent line, or on
    one the train under way still holds (`_being_landed()`), whatever its worktree shows (599);
    `closed` once it has one; `dropped`; `self`; `unknown`, naming no open or closed change.
    Matched by `names_change()`."""
    trees = _change_trees(root)
    closed = list(factory.closes(root, base)[0])
    landing = _being_landed(root)
    out = []
    for ident in ids:
        if me and factory.names_change(me, ident):
            out.append((ident, "self", me))
        elif name := next((n for n in closed if factory.names_change(n, ident)), None):
            out.append((ident, "closed", name))
        elif name := next((n for n in landing if factory.names_change(n, ident)), None):
            out.append((ident, "waits", name))
        elif live := [n for n, t in trees.items() if factory.names_change(n, ident)
                      and t["stage"] != "dropped"]:  # fmt: skip
            out.append((ident, "waits", live[0]))
        elif gone := [n for n in trees if factory.names_change(n, ident)]:
            out.append((ident, "dropped", gone[0]))
        else:
            out.append((ident, "unknown", None))
    return out


def named_paths(tracked: list[str], texts: list[str]) -> tuple[set[str], set[str]]:
    """The tracked files and directories `texts` name: each backticked span, and each bare token
    holding a `/` or a file extension, kept when a tracked path is it, or sits under it (a
    directory), or, for a name with no `/`, is the one tracked path with that basename. The change
    folders are never named."""
    work = factory.work_rel(Path()) + "/"
    paths = [p for p in tracked if not p.startswith(work)]
    have = set(paths)
    by_name: dict[str, list[str]] = {}
    for p in paths:
        by_name.setdefault(p.rsplit("/", 1)[-1], []).append(p)
    files: set[str] = set()
    dirs: set[str] = set()
    for text in texts:
        tokens = factory.NAMED_SPAN_RE.findall(text) + [
            t for t in factory.NAMED_TOKEN_RE.findall(text)
            if "/" in t or factory.NAMED_EXT_RE.search(t.rstrip("."))
        ]  # fmt: skip
        for raw in tokens:
            t = raw.strip().rstrip(".,;:)").lstrip("(").removeprefix("./")
            slash, t = "/" in t, t.rstrip("/")
            if not t or (t + "/").startswith(work):
                continue
            if not slash:
                # A bare name: only the one tracked path with that basename.
                if len(by_name.get(t, [])) == 1:
                    files.add(by_name[t][0])
            elif t in have:
                files.add(t)
            elif any(p.startswith(t + "/") for p in paths):
                dirs.add(t)
    return files, dirs


def named_symbols(texts: list[str], tracked: list[str]) -> set[str]:
    """The functions, symbols and section names `texts` name (302 R2): each backticked span that
    is an identifier or a dotted name, maybe ending `()`, as its last dotted part; each backticked
    span starting `#`, its `#`s dropped; each single-asterisk italic, as a section name, which
    may wrap across one line (its whitespace read as one space) and keeps a code span's text, its
    backticks dropped, a `*` inside code opening or closing none. A span `named_paths()` takes as
    a tracked path is never a symbol."""
    found: set[str] = set()
    for text in texts:
        for span in factory.NAMED_SPAN_RE.findall(text):
            span = span.strip()
            if any(named_paths(tracked, [f"`{span}`"])):
                continue
            if span.startswith("#"):
                if name := span.lstrip("#").strip():
                    found.add(name)
            elif m := factory.SYMBOL_SPAN_RE.match(span):
                found.add(m.group(1))
        prose = factory.NAMED_SPAN_RE.sub(
            lambda m: m.group(1).replace("*", factory.CODE_STAR), text
        )
        found.update(
            " ".join(m.split()).replace(factory.CODE_STAR, "*")
            for m in factory.ITALIC_RE.findall(prose)
        )
    return found


def _md_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    heads = []
    fenced = False
    for i, line in enumerate(lines, 1):
        if factory.FENCE_RE.match(line):
            fenced = not fenced
        elif not fenced and (m := factory.HEADING_RE.match(line)):
            heads.append((len(m.group(1)), m.group(2), i))
    spans = []
    for k, (level, name, at) in enumerate(heads):
        end = next((h[2] - 1 for h in heads[k + 1 :] if h[0] <= level), len(lines))
        spans.append((name, at, end))
    return spans


def _string_after(line: str, open_quote: str | None) -> str | None:
    """The triple quote still open after `line`, given the one open before it: a one-line string
    and a `#` comment are skipped, so a `'''` inside either opens nothing."""
    i = 0
    while i < len(line):
        if open_quote:
            end = line.find(open_quote, i)
            if end < 0:
                return open_quote
            i, open_quote = end + 3, None
        elif line[i] == "#":
            return None
        elif line[i : i + 3] in ('"""', "'''"):
            open_quote, i = line[i : i + 3], i + 3
        elif line[i] in "\"'":
            quote, i = line[i], i + 1
            while i < len(line) and line[i] != quote:
                i += 2 if line[i] == "\\" else 1
            i += 1
        else:
            i += 1
    return open_quote


def _code_spans(lines: list[str]) -> list[tuple[str, int, int]]:
    # Each line's indent, or None for a line that ends no span: blank, a comment, a closing
    # bracket, or inside a triple-quoted string.
    indents: list[int | None] = []
    in_string = None
    for line in lines:
        body = line.strip()
        starts = in_string is None
        in_string = _string_after(line, in_string)
        ends_none = not body or body.startswith(("#", "//", ")", "]", "}"))
        indents.append(None if not starts or ends_none else len(line) - len(line.lstrip()))
    found = []
    for i, line in enumerate(lines):
        if indents[i] is None:
            continue
        if m := factory.DEF_RE.match(line):
            name, indent = m.group(2), len(m.group(1))
        elif (m := factory.TOP_NAME_RE.match(line)) and not keyword.iskeyword(m.group(1)):
            name, indent = m.group(1), 0
        else:
            continue
        start = i
        while start and lines[start - 1].strip().startswith("@") and indents[start - 1] == indent:
            start -= 1
        end = next(
            (
                j
                for j in range(i + 1, len(lines))
                if indents[j] is not None and indents[j] <= indent
            ),
            len(lines),
        )
        found.append((name, start + 1, end))
    return found


def symbol_spans(path: str, text: str) -> list[tuple[str, int, int]]:
    """Each definition in a file's `text`, as `(name, first, last)`, lines counted from 1 (302
    R3). In a `.md` file, each heading outside a fence, to the line before the next heading of the
    same or a higher level. In any other file, each `def`, `class` or `function` line at any
    indentation (from the decorators just above it), and each top-level `NAME =` or `NAME:` line,
    each to the line before the next non-blank, non-comment line indented no deeper; a line
    closing a bracket, or inside a triple-quoted string, ends nothing, so a multi-line literal is
    one span. A data file (`DATA_SUFFIXES`: TOML, YAML, JSON) has none: its keys are no code."""
    lines = text.splitlines()
    if path.endswith(".md"):
        return _md_spans(lines)
    return [] if path.endswith(factory.DATA_SUFFIXES) else _code_spans(lines)


def _hunks(diff: str) -> list[tuple[int, int]]:
    """The old side of each hunk in a `git diff -U0`'s output, as `(first, last)`: an insertion
    (`-a,0`) lies at old line `a`. Only the `@@` headers are read, never a path."""
    found = []
    for m in factory.HUNK_RE.finditer(diff):
        first, count = int(m.group(1)), int(m.group(2) or 1)
        found.append((first, first + max(count, 1) - 1))
    return found


def overlap_of(
    tree: Path, fork: str | None, path: str, symbols: set[str], sensitive: list[str]
) -> dict:
    """One shared path's measure (302 R1): `added` and `removed`, the open change's lines against
    its `fork`; `lines`, the file's length there; `layout_only`, the two texts equal once every
    run of whitespace is one space; `named`, the `symbols` the file defines (`symbol_spans()` at
    the fork); `touched`, those a hunk's old side reaches, every one when the file is new or
    deleted, none when the edit is layout only; `sensitive`, `risk_paths()` over the base
    branch's `[review] sensitive`; `unread`, when git couldn't say."""
    out = {"path": path, "added": 0, "removed": 0, "lines": 0, "layout_only": False,
           "named": [], "touched": [], "sensitive": bool(factory.risk_paths([path], sensitive)),
           "unread": False}  # fmt: skip
    try:
        at_fork = (
            factory._git_z(tree, "ls-tree", "-z", "--name-only", fork, "--", path) if fork else None
        )
        # One field, unstripped: a file's text holds no NUL, and `_git()`'s strip would shift
        # its first lines.
        old = factory._git_z(tree, "show", f"{fork}:{path}") if at_fork else None
        # Git's own diff whatever the user's config: no external tool, textconv or colour, any of
        # which leaves no `@@` line to read.
        plain = ("--no-ext-diff", "--no-textconv", "--no-color", "--no-renames")
        diff = factory._git(tree, "diff", "-U0", *plain, fork, "--", path) if fork else None
        numstat = (
            factory._git_z(tree, "diff", "--numstat", "-z", *plain, fork, "--", path)
            if fork
            else None
        )
    except UnicodeDecodeError:
        at_fork = old = diff = numstat = None
    if at_fork is None or diff is None or numstat is None or (at_fork and old is None):
        return {**out, "unread": True}
    old_text = "".join(old) if at_fork else None
    try:
        new_text = (tree / path).read_text(encoding="utf-8", errors="replace")
    except OSError:
        new_text = None
    counts = numstat[0].split("\t") if numstat else []
    if len(counts) >= 2 and counts[0].isdigit() and counts[1].isdigit():
        out["added"], out["removed"] = int(counts[0]), int(counts[1])
    elif old_text is None and new_text is not None:
        out["added"] = len(new_text.splitlines())
    out["lines"] = len(old_text.splitlines()) if old_text is not None else 0
    spans = symbol_spans(path, old_text if old_text is not None else new_text or "")
    named = sorted({name for name, _, _ in spans if _names_span(symbols, name, path)})
    out["named"] = named
    if old_text is not None and new_text is not None:
        out["layout_only"] = " ".join(old_text.split()) == " ".join(new_text.split())
        hunks = [] if out["layout_only"] else _hunks(diff)
        out["touched"] = sorted({
            name for name, first, last in spans
            if name in named and any(a <= last and b >= first for a, b in hunks)
        })  # fmt: skip
    else:
        out["touched"] = named
    return out


def _names_span(symbols: set[str], span: str, path: str) -> bool:
    """Whether a named symbol matches a definition's name: by name in code; in a `.md` file, a
    heading whose text, `` ` `` and `*` dropped, is a named section (case aside) or holds a named
    symbol as a whole word."""
    if not path.endswith(".md"):
        return span in symbols
    text = span.replace("`", "").replace("*", "")
    return any(
        s.lower() == text.lower() or re.search(rf"(?<!\w){re.escape(s)}(?!\w)", text)
        for s in symbols
    )


def _tracked(root: Path, base: str) -> list[str]:
    return factory._git_z(root, "ls-tree", "-r", "-z", "--name-only", base) or []


def change_texts(folder: Path) -> list[str]:
    """What a change says it touches: its `intent.md`, and its `spec.md`, or the spec-writer's
    draft while `spec.md` is the scaffold."""
    texts = [(folder / "intent.md").read_text(encoding="utf-8")]
    spec = folder / "spec.md"
    text = spec.read_text(encoding="utf-8") if spec.is_file() else ""
    if (not text or factory._scaffold(text)) and (
        folder / factory.run_records.SPEC_DRAFT
    ).is_file():
        text = (folder / factory.run_records.SPEC_DRAFT).read_text(encoding="utf-8")
    return [*texts, text] if text else texts


def waits_on(
    root: Path, base: str, deps: list[str], me: str | None, texts: list[str]
) -> tuple[list[dict], list[str]]:
    """What a build of change `me` (None for a seed) waits on, as `{change, why, hold}` by number,
    and the warnings: each id on `deps` that `dep_states()` says `waits` (`why` `depends_on`), then
    each other open change whose diff (`_changed_paths()`) touches a path `texts` name
    (`edits <paths>`), never one that is closed, dropped, or waits on `me` itself (a cycle). An
    `edits` wait also carries `overlap`, each shared path's measure (`overlap_of()`).

    The rule (460 R1, after 302 R6): a wait's `hold` is true for `depends_on` alone, or for a
    path git couldn't read (`unread`), which errs towards asking. The overlap's measure is shown
    and never decides: the same code (a shared path that is not `layout_only`, a rewrap, and has
    a symbol on `touched`, one `named_symbols()` reads in `texts` whose span in the file,
    `symbol_spans()` at the open change's fork, the open change's diff reaches), a file the texts
    only mention, a named function the open change leaves alone, its size and `sensitive`. The
    landing train absorbs them all, and the question names the same code (`same_code()`) so the
    person can still type the hold."""
    found: dict[str, list[str]] = {}
    overlaps: dict[str, list[dict]] = {}
    warnings = []
    for ident, state, name in dep_states(root, base, deps, me):
        if state == "waits":
            found.setdefault(name, []).append("depends_on")
        elif state == "dropped":
            warnings.append(f"depends_on: {ident} names {name}, a dropped change: nothing waits")
        elif state == "self":
            warnings.append(f"depends_on: {ident} names this change itself")
        elif state == "unknown":
            warnings.append(f"depends_on: {ident} names no open or closed change")
    tracked = _tracked(root, base)
    files, dirs = named_paths(tracked, texts)
    if files or dirs:
        symbols = named_symbols(texts, tracked)
        sensitive = factory._sensitive(root, base)
        closed = factory.closes(root, base)[0]
        for name, t in _change_trees(root).items():
            if name == me or name in closed or t["stage"] == "dropped":
                continue
            if me and any(factory.names_change(me, d) for d in t["depends_on"]):
                continue
            touched = [
                p for p in factory._changed_paths(t["tree"], base)
                if p in files or any(p.startswith(d + "/") for d in dirs)
            ]  # fmt: skip
            if touched:
                found.setdefault(name, []).append("edits " + ", ".join(touched))
                fork = factory._git(t["tree"], "merge-base", base, "HEAD")
                overlaps[name] = [
                    overlap_of(t["tree"], fork, p, symbols, sensitive) for p in touched
                ]
    order = sorted(found, key=lambda n: int(factory.DIR_RE.match(n).group(1)))
    waits = []
    for n in order:
        wait = {"change": n, "why": "; ".join(found[n])}
        if n in overlaps:
            wait["overlap"] = overlaps[n]
        wait["hold"] = "depends_on" in found[n] or any(o["unread"] for o in overlaps.get(n, []))
        waits.append(wait)
    return waits, warnings


def release_state(root: Path, folder: Path, start: dict) -> dict | None:
    """Whether an approving hold starts its run now (303 R5), from `runs/held.md` and `start`'s
    reading of the change (`_start_out()`): `approves`, `on`, `since`, `starts` and `why`, each
    condition that failed in words. `starts` only when the record is vouched, unspent (no
    `RELEASED:`), every id it waits on reads `closed`, no wait that holds (`depends_on`, or an
    unread path) is missing from `HELD:` and `SEEN:` (460 R7: a new overlap is shown and stops
    nothing), the run as it stands has the approved digest, and the change is still where a hold
    may stand, with no restart, upgrade or reask. None for no record, or a plain one."""
    record = held_record(folder)
    if record is None or record["approves"] is None:
        return None
    why = []
    if not factory.vouched(root, folder, folder / factory.run_records.HELD):
        why.append(f"{factory.run_records.HELD.as_posix()} isn't one the script wrote: the "
                   "records ledger doesn't vouch for it")  # fmt: skip
    if record["released"]:
        why.append(f"its yes was spent: released {record['released']}")
    base = start.get("base") or factory._base(root)
    waiting = []
    for each, state, _ in dep_states(root, base, record["on"], folder.name) if base else []:
        if state == "waits":
            waiting.append(each)
        elif state == "dropped":
            why.append(f"{each} was dropped, not landed")
        elif state == "unknown":
            why.append(f"{each} names no open or closed change")
        elif state == "self":
            why.append(f"{each} names {folder.name} itself")
    if waiting:
        why.append(f"{factory.STILL_WAITS}{factory._listed(waiting)}")
    weighed = [*record["on"], *record["seen"]]
    # Only a wait that holds is new to the yes (460 R7): an overlap, same code or not, is shown as
    # the run starts and stops nothing.
    new = [w for w in start.get("waits_on") or [] if w.get("hold")
           and not any(factory.names_change(w["change"], i) for i in weighed)]  # fmt: skip
    if new and start.get("hold"):
        why.append("a new wait the yes didn't weigh: " + factory._listed(
            [f"{w['change']} ({wait_text(w)})" for w in new]))  # fmt: skip
    tier, stage = start.get("tier"), start.get("stage")
    fast = factory._base_command(root, base, "round_check") if base else None
    if base is None or factory.run_digest(
        factory._run_fields(root, tier, folder), factory._base_check(root, base),
        factory._sensitive(root, base), fast,
    ) != record["run"]:  # fmt: skip
        why.append(
            "the run the yes approved is not the run that would start now: the base branch's "
            "factory config or gate changed"
        )
    if (tier, stage) not in factory.HOLDS:
        why.append(f"{folder.name} is tier {tier} at stage: {stage}, past where a hold stands")
    if start.get("restart") or start.get("upgraded") or start.get(factory.REASK):
        why.append(f"{folder.name} has a restart, an upgrade or a reask under way")
    return {"approves": record["approves"], "on": record["on"], "since": record["since"],
            "starts": not why, "why": why}  # fmt: skip


def _id_key(ident: str) -> int:
    m = re.match(r"\d+", ident)
    return int(m.group()) if m else 0


def set_depends(text: str, ids: list[str]) -> str:
    """`text` with its `depends_on:` line set to `[<ids>]`, in place (a block list's items
    folded into it), or one added before the frontmatter's closing `---`; every other byte as it
    was, never through YAML."""
    lines = text.splitlines(keepends=True)
    end = next(i for i, ln in enumerate(lines) if i and ln.strip() == "---")
    value = f"depends_on: [{', '.join(ids)}]"
    for i, line in enumerate(lines[1:end], 1):
        key, sep, rest = line.partition(":")
        if sep and key.strip() == "depends_on":
            stop = i + 1
            while not rest.strip() and stop < end and factory.DEP_ITEM_RE.match(lines[stop]):
                stop += 1
            eol = line[len(line.rstrip("\r\n")) :] or "\n"
            return "".join([*lines[:i], value + eol, *lines[stop:]])
    eol = lines[end - 1][len(lines[end - 1].rstrip("\r\n")) :] or "\n"
    return "".join([*lines[:end], value + eol, *lines[end:]])


def spend_hold(root: Path, folder: Path) -> str:
    """Spend the approving hold in `folder`: `RELEASED: <UTC stamp>` added to `runs/held.md`,
    vouched before it is written, so the record approves nothing again; the stamp. Raises OSError,
    writing nothing, when the ledger can't vouch for it. `hold --release` spends it on its run,
    and `start` on the question a stop asks (303 D5)."""
    text = held_record(folder)["text"]
    stamp = factory._stamp_of(factory._clock())
    text = (text if text.endswith("\n") else text + "\n") + f"RELEASED: {stamp}\n"
    path = folder / factory.run_records.HELD
    factory._vouch(root, folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")
    return stamp


def hold_release(root: Path, ident: str) -> int:
    """`hold --release` (303 R6): spend an approving hold on the one run it approved, adding
    `RELEASED: <UTC stamp>`, vouched before it is written, only when `release_state()` says it
    starts; refused otherwise, writing nothing, naming each `why`."""
    start, folder = factory._start_out(root, ident, "build")
    if start["refusals"]:
        return factory.emit({"change": start["change"], "refusals": start["refusals"]}, 1)
    out: dict = {"change": folder.name}
    state = release_state(root, folder, start)
    if state is None:
        held = factory.run_records.HELD.as_posix()
        why = f"{held} approves no run: a plain hold asks again at start"
        return factory.emit({**out, "refusals": [why]}, 1)
    if not state["starts"]:
        return factory.emit({**out, "released": state, "refusals": state["why"]}, 1)
    try:
        stamp = spend_hold(root, folder)
    except OSError as e:
        why = f"couldn't vouch for {factory.run_records.HELD.as_posix()}, so wrote nothing: {e}"
        return factory.emit({**out, "refusals": [why]}, 1)
    return factory.emit(
        {**out, "approves": state["approves"], "on": state["on"], "released": stamp}
    )


def _pause(seconds: float) -> None:
    """Sleep `seconds`: `hold --wait`'s one pause, which the tests stand in for; the memo is
    emptied after it (385 R3)."""
    time.sleep(max(0.0, seconds))
    factory._git_forget()


def hold_wait(root: Path, ident: str) -> int:
    """`hold --wait` (303 R7): read `dep_states()` for the record's ids every `HOLD_POLL` seconds
    until none reads `waits`, the record is gone or won't read, the change's `(tier, stage)` has
    left `HOLDS` (or its intent is gone), or `HOLD_WAIT` seconds have passed; then print
    `start`'s `released`, the reading the build skill acts on, or `released: null` when the
    change's folder is gone (dropped and closed while it waited). Writes nothing."""
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    bound = time.monotonic() + factory.HOLD_WAIT
    base = factory._base(root)
    while base is not None:
        record = held_record(folder)
        if record is None:
            break
        try:
            meta = factory.run_records.frontmatter(
                (folder / "intent.md").read_text(encoding="utf-8")
            )
        except (OSError, UnicodeDecodeError):
            break
        tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
        if (tier, meta.get("stage")) not in factory.HOLDS:
            break
        if not any(s == "waits" for _, s, _ in dep_states(root, base, record["on"], folder.name)):
            break
        if time.monotonic() >= bound:
            break
        _pause(factory.HOLD_POLL)
    out = {"change": folder.name, "released": None}
    if not (folder / "intent.md").is_file():
        return factory.emit(out)
    start, _ = factory._start_out(root, ident, "build")
    out["released"] = start.get("released")
    if start["refusals"]:
        return factory.emit({**out, "refusals": start["refusals"]}, 1)
    return factory.emit(out)


def cmd_hold(
    root: Path, ident: str, on: str | None, approves: str | None = None, run: str | None = None,
    release: bool = False, wait: bool = False,
) -> int:  # fmt: skip
    """Hold change `ident` until the changes `on` names land (291 R6), after the person's yes:
    its `depends_on:` set to the union of its ids and `on`'s, ascending, by `set_depends()`, and
    `runs/held.md` written with them, a UTC stamp and each one's kind (650 R5), unless it already
    says them. An id is an `overlap` when `waits_on()`, read before the hold, gives it a wait that
    doesn't hold, or the record there already kinds it so; a `dependency` otherwise. A record with
    no kinds is never rewritten for them alone (650 R7). A hold on overlaps alone is offered on the
    ones in the same code (`held_question()`), the rest then `SEEN:`. No agent, no
    host command, no git write, no stage moved. Refused, writing nothing (R7), under a live
    autopilot run, for no such change, outside a fresh start (`HOLDS`), for no id, an id naming
    the change itself, or one `start` wouldn't wait on now (`dep_states()`).

    With `approves` (303 R3), the hold's answer approved the run `start` showed: the record adds
    `APPROVES:` (`build`, or `spec` for a Tier 2 at `stage: plan`, whose spec-writer alone it
    starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
    the other open changes it overlaps (`waits_on()`, each wait's `hold` false) that the question
    named as the train's to absorb, and the records ledger vouches for it before it is written
    (`_vouch()`). Refused, writing nothing, for a `run` that isn't, `approves` without `run` or
    `run` without `approves`, and an approval off its stage. `release` (R6) spends an approving
    hold whose `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses
    otherwise, naming why; `wait` (R7) waits it out (`hold_wait()`). Every form is refused under
    autopilot (R12)."""
    if factory.autopilot_running(root):
        return factory.emit(
            {"refusals": ["a hold is the person's answer: never under autopilot"]}, 1
        )
    if release or wait:
        if on or approves or run or (release and wait):
            why = "--release and --wait each stand alone: no --on, --approves or --run"
            return factory.emit({"refusals": [why]}, 1)
        return hold_wait(root, ident) if wait else hold_release(root, ident)
    folder, refusal = factory.find_change(root, ident)
    if refusal:
        return factory.emit({"refusals": [refusal]}, 1)
    intent = folder / "intent.md"
    text = intent.read_text(encoding="utf-8")
    meta = factory.run_records.frontmatter(text)
    tier = int(meta["tier"]) if meta.get("tier", "").isdigit() else None
    stage = meta.get("stage")
    out: dict = {"change": folder.name, "refusals": []}
    if (tier, stage) not in factory.HOLDS:
        allowed = " or ".join(f"tier {t} at stage: {s}" for t, s in sorted(factory.HOLDS))
        out["refusals"].append(
            f"a hold is for {allowed}, before any builder; {folder.name} is tier {tier} at "
            f"stage: {stage}"
        )
    if bool(approves) != bool(run):
        out["refusals"].append(
            "--approves and --run go together: the run start showed, and what its yes approves"
        )
    elif approves == "spec" and (tier, stage) != (2, "plan"):
        out["refusals"].append(
            f"--approves spec is for a Tier 2 at stage: plan, whose spec is drafted once the hold "
            f"is released; {folder.name} is tier {tier} at stage: {stage}"
        )
    elif approves == "build" and (tier, stage) == (2, "plan"):
        out["refusals"].append(
            f"--approves build needs the spec written first: {folder.name} is a Tier 2 at "
            "stage: plan (write-spec, then stage design, then hold)"
        )
    ids = factory.DEP_ID_RE.findall(on or "")
    base = factory._base(root)
    if not ids:
        out["refusals"].append("--on names no change to wait on")
    elif base is None:
        out["refusals"].append("no base branch: set [git] base in .sdlc/config.toml")
    if out["refusals"]:
        return factory.emit(out, 1)
    if run and run != factory.run_digest(
        factory._run_fields(root, tier, folder), factory._base_check(root, base),
        factory._sensitive(root, base), factory._base_command(root, base, "round_check"),
    ):  # fmt: skip
        out["refusals"].append(f"the run changed since it was shown: run start {ident} again")
        return factory.emit(out, 1)
    waited = []
    for each, state, name in dep_states(root, base, ids, folder.name):
        if state == "waits":
            waited.append(factory.DIR_RE.match(name).group(1))
        elif state == "self":
            out["refusals"].append(f"{each} names {folder.name} itself")
        else:
            what = {"closed": f"{name} has closed", "dropped": f"{name} was dropped"}.get(
                state, "no open change"
            )
            out["refusals"].append(
                f"{each} names {what}: nothing to wait on; run start {ident} again"
            )
    if out["refusals"]:
        return factory.emit(out, 1)
    merged: dict[int, str] = {}
    for each in [*factory.depends_ids(text), *waited]:
        merged.setdefault(_id_key(each), each)
    ids = [merged[k] for k in sorted(merged)]
    held_text = set_depends(text, ids)
    record = folder / factory.run_records.HELD
    shown, _ = waits_on(root, base, factory.depends_ids(text), folder.name, change_texts(folder))
    seen = []
    if approves:
        # The overlaps the yes saw beside what it holds on, which the train absorbs (302 R9): every
        # wait whose `hold` is false, the same code included since 460, so only a wait that holds
        # (`depends_on`, or an unread path), opened while the question was open, is never seen.
        seen = [factory.DIR_RE.match(w["change"]).group(1) for w in shown if not w["hold"]
                and not any(factory.names_change(w["change"], i) for i in ids)]  # fmt: skip
    now = held_record(folder)
    was = (now or {}).get("kinds") or {}
    overlaps = [w["change"] for w in shown if not w["hold"]]
    kinds = {i: "overlap" if was.get(i) == "overlap"
             or any(factory.names_change(n, i) for n in overlaps) else "dependency"
             for i in ids}  # fmt: skip
    want = (ids, approves, run, seen, None)
    body = None
    if now is None or (
        now["on"], now["approves"], now["run"], now["seen"], now["released"]
    ) != want or (now["kinds"] is not None and now["kinds"] != kinds):  # fmt: skip
        body = f"HELD: {', '.join(ids)}\nSINCE: {factory._stamp_of(factory._clock())}\n"
        body += f"KINDS: {', '.join(f'{i} {kinds[i]}' for i in ids)}\n"
        if approves:
            body += f"APPROVES: {approves}\nRUN: {run}\n"
            body += f"SEEN: {', '.join(seen)}\n" if seen else ""
            try:
                factory._vouch(root, folder, record, body)
            except OSError as e:
                held = factory.run_records.HELD.as_posix()
                why = f"couldn't vouch for {held}, so wrote nothing: {e}"
                return factory.emit({**out, "refusals": [why]}, 1)
    if held_text != text:
        intent.write_text(held_text, encoding="utf-8", newline="\n")
    if body is not None:
        record.parent.mkdir(parents=True, exist_ok=True)
        record.write_text(body, encoding="utf-8", newline="\n")
    out.update(depends_on=ids, held=record.relative_to(root).as_posix(), approves=approves)
    return factory.emit(out)
