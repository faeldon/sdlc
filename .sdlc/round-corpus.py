# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""The round selector's corpus, drawn from history: every gate failure since the round check began
whose output names a failing test file, for `tests/test_round_tests.py` to try the selector on.

`.sdlc/round-tests.py` picks a build round's tests; a pick narrower than it should be lets a round
go green that the landing then catches. Each `Close NNN-slug` commit on the base branch's
first-parent line from `--since` (321, the round check's first change, by default) has as its
first parent the change's landed commit, which still holds the change's folder (`.sdlc/work/`, or
`work/` where history kept it there). In it, every `build/round-*.gate.md` and
`build/land-*.gate.md` keeps each attempt under `## Attempt <k>` (`factory.py`'s
`read_gate_file()`, whose line rules `attempts()` copies). Each attempt with `Verdict: FAIL` whose
output's tail names a `tests/test_*.py` is a case: the change's number, the definitions its
landed diff touched in a script (the selector's own `_touched()` on both sides, kept where a graph
file in this checkout still defines them), and the failing file. A file `tests/` no longer holds,
and a case whose every definition is gone, are dropped and counted on stderr; a diff that touched
no definition keeps its empty set.

It prints the corpus as JSON on stdout, `{"since": N, "cases": [[change, [definitions], file],
...]}`, sorted, which the builder saves as `.sdlc/round-corpus.json`: CI's checkout is shallow, so
the suite reads the saved copy, never history. It runs nothing but `git`, and writes nothing.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path, PurePosixPath

SELECTOR = Path(__file__).resolve().with_name("round-tests.py")
SINCE = 321
DEFAULT_BASE = "main"
# Where a change's folder has lived, newest first.
FOLDERS = (".sdlc/work", "work")
CLOSE_RE = re.compile(r"^Close (\d{3,})-(\S+)$")
RECORD_RE = re.compile(r"/build/(?:round|land)-\d+\.gate\.md$")
FAILING_RE = re.compile(r"\btests/test_\w+\.py\b")
# Copies of `factory.py`'s gate record line rules (`read_gate_file()`), pinned by
# `test_the_corpus_reads_gate_records_as_the_factory_does`.
ATTEMPT = "## Attempt "
ATTEMPT_VERDICT_RE = re.compile(r"^Verdict: (PASS|FAIL)\s*$")
TAIL_RE = re.compile(r"^Last \d+ lines of its output:\s*$")


def _load_selector():
    spec = importlib.util.spec_from_file_location("round_tests_for_corpus", SELECTOR)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


rounds = _load_selector()


def _git(root: Path, *args: str) -> str | None:
    """stdout of a git command run in `root`, or None when it fails."""
    done = subprocess.run(
        ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace"
    )
    return done.stdout if done.returncode == 0 else None


def base_branch(root: Path) -> str | None:
    """`[git] base` from the checkout's config, else `main` when it exists, else the local branch
    `origin/HEAD` names: `_resolve_trunk()`'s order."""
    config = root / ".sdlc" / "config.toml"
    if config.is_file():
        try:
            given = tomllib.loads(config.read_text(encoding="utf-8")).get("git", {}).get("base")
        except tomllib.TOMLDecodeError:
            given = None
        if given:
            return given
    if _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{DEFAULT_BASE}") is not None:
        return DEFAULT_BASE
    remote = (_git(root, "symbolic-ref", "-q", "--short", "refs/remotes/origin/HEAD") or "").strip()
    name = remote.removeprefix("origin/")
    named = remote.startswith("origin/") and name
    if named and _git(root, "rev-parse", "--verify", "-q", f"refs/heads/{name}") is not None:
        return name
    return None


def attempts(text: str) -> list[dict]:
    """A gate record's attempts, oldest first, each its `verdict` (None before its `Verdict:`
    line) and its output's `tail`, unindented: `read_gate_file()`'s line rules."""
    found: list[dict] = []
    in_tail = False
    for line in text.splitlines():
        if line.startswith(ATTEMPT):
            found.append({"verdict": None, "tail": []})
            in_tail = False
        elif in_tail and line.startswith("    "):
            found[-1]["tail"].append(line[4:])
        elif found and TAIL_RE.match(line):
            in_tail = True
        elif found and (m := ATTEMPT_VERDICT_RE.match(line)):
            found[-1]["verdict"] = m.group(1)
    return found


def failing_files(text: str) -> set[str]:
    """Every `tests/test_*.py` the tail of a failed attempt in a gate record names."""
    return {
        name
        for attempt in attempts(text)
        if attempt["verdict"] == "FAIL"
        for line in attempt["tail"]
        for name in FAILING_RE.findall(line)
    }


def closes(root: Path, base: str, since: int) -> list[tuple[str, str, str]]:
    """Each `Close NNN-slug` commit on `base`'s first-parent line from change `since`, as
    `(number, slug, commit)`, oldest first."""
    log = _git(root, "log", "--first-parent", "--format=%H%x00%s", base) or ""
    found = []
    for line in log.splitlines():
        sha, _, subject = line.partition("\x00")
        m = CLOSE_RE.match(subject)
        if m and int(m.group(1)) >= since:
            found.append((m.group(1), m.group(2), sha))
    return found[::-1]


def records(root: Path, landed: str, folder: str) -> list[str]:
    """The gate records the landed commit holds in the change's folder, wherever it lived."""
    roots = [f"{top}/{folder}/build" for top in FOLDERS]
    listed = _git(root, "ls-tree", "-r", "--name-only", landed, "--", *roots) or ""
    return sorted(p for p in listed.splitlines() if RECORD_RE.search(p))


def touched(root: Path, landed: str) -> set[str]:
    """The definitions the landed commit's diff against its parent touched in a script, on either
    side (`_touched()`)."""
    paths = _git(root, "diff", "--name-only", "--no-renames", f"{landed}^", landed) or ""
    names: set[str] = set()
    for path in paths.splitlines():
        if rounds.kind(path) != "script":
            continue
        diff = _git(root, "diff", "-U0", "--no-renames", "--no-color", "--no-ext-diff",
                    f"{landed}^", landed, "--", path) or ""  # fmt: skip
        before, after = [], []
        for m in rounds.HUNK_RE.finditer(diff):
            a, b = int(m.group(1)), int(m.group(2) or 1)
            c, d = int(m.group(3)), int(m.group(4) or 1)
            before += range(a, a + b)
            after += range(c, c + d)
        old = _git(root, "show", f"{landed}^:{path}") or ""
        new = _git(root, "show", f"{landed}:{path}") or ""
        names |= rounds._touched(old, before)[0] | rounds._touched(new, after)[0]
    return names


def defined(root: Path) -> set[str]:
    """Every top-level name the checkout's graph files define now."""
    found: set[str] = set()
    for _, text in rounds._graph_texts(root):
        for _, _, names in rounds.spans(text) or []:
            found |= names
    return found


def corpus(root: Path, since: int, base: str) -> tuple[list[list], dict[str, int]]:
    """The cases, sorted, and what was dropped, by reason."""
    held = defined(root)
    cases: set[tuple[str, tuple[str, ...], str]] = set()
    dropped = {"test file gone": 0, "definitions gone": 0}
    for number, slug, close in closes(root, base, since):
        landed = _git(root, "rev-parse", "--verify", "-q", f"{close}^1")
        if landed is None:
            continue
        landed = landed.strip()
        failing: set[str] = set()
        for record in records(root, landed, f"{number}-{slug}"):
            failing |= failing_files(_git(root, "show", f"{landed}:{record}") or "")
        if not failing:
            continue
        names = touched(root, landed)
        kept = names & held
        for file in sorted(failing):
            if not (root / PurePosixPath(file)).is_file():
                dropped["test file gone"] += 1
            elif names and not kept:
                dropped["definitions gone"] += 1
            else:
                cases.add((number, tuple(sorted(kept)), file))
    return [[n, list(d), f] for n, d, f in sorted(cases)], dropped


def render(since: int, cases: list[list]) -> str:
    """The corpus as JSON, one case a line, so a regeneration diffs line by line."""
    if not cases:
        return f'{{"since": {since}, "cases": []}}\n'
    body = ",\n".join(f"  {json.dumps(case)}" for case in cases)
    return f'{{"since": {since}, "cases": [\n{body}\n]}}\n'


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Draw the round selector's corpus from history.")
    parser.add_argument("--since", type=int, default=SINCE, help="the first change to read")
    parser.add_argument("--base", help="the base branch (default: as `sdlc.py` resolves it)")
    args = parser.parse_args(argv)
    root = Path.cwd()
    base = args.base or base_branch(root)
    if base is None:
        print("round-corpus: no base branch", file=sys.stderr)
        return 1
    cases, dropped = corpus(root, args.since, base)
    sys.stdout.write(render(args.since, cases))
    for reason, count in dropped.items():
        print(f"round-corpus: dropped {count}: {reason}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
