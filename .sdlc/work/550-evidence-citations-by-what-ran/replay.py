# /// script
# requires-python = ">=3.11"
# ///
"""550 R12: every committed evidence record and its reply, judged by the base's judge and this one.

`SDLC_BASE=<commit> uv run --quiet --script replay.py` from the checkout's root. Each record is read
from the parent of the commit that removed its folder, and filed with its reply in a scratch folder;
the tree is left as it was. It exits 1 on a citation the base's judge took and this one refuses, or
one refused as never ran whose command, leading `cd` dropped, starts a recorded call or follows a
separator in one. It prints every citation only this judge takes, and for each line of a committed
`runs/never-ran.jsonl` whether its citation, judged on the runs before its mend, would now pass.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import types
from pathlib import Path

JUDGE = "plugins/factory/scripts/evidence.py"
RECORD = re.compile(r"^(?P<folder>.*/(?P<name>\d{3,}-[^/]+))/build/(?P<stem>[a-z]+-\d+)"
                    r"(?:\.(?P<role>[a-z-]+))?\.evidence\.md$")  # fmt: skip


def git(*args: str) -> str:
    done = subprocess.run(["git", *args], capture_output=True, check=True)
    return done.stdout.decode("utf-8", "replace")


def judge(source: str, name: str) -> types.ModuleType:
    """An `evidence.py` of its own, its `factory` the few names it reaches: a committed record is
    vouched for here, and its text already holds the placeholders."""
    module = types.ModuleType(name)
    exec(compile(source, name, "exec"), module.__dict__)

    def placeholders(text: str, root: Path) -> str:
        return text.replace(root.as_posix(), f"<path-to-clone>/.claude/worktrees/{root.name}")

    def own_folder(text: str, slug: str) -> str:
        number = slug.split("-", 1)[0]
        return re.sub(rf"\bwork/{number}\*?+(?![\w-])", f"work/{slug}", text)

    module.factory = types.SimpleNamespace(
        vouched=lambda *a: True, _vouch=lambda *a: None, _placeholders=placeholders,
        _own_folder=own_folder, evidence_redact=lambda root: (),
    )  # fmt: skip
    return module


def removed(pathspec: str) -> list[tuple[str, str]]:
    """Each `(commit before, path)` of the files matching `pathspec` a commit removed."""
    out, commit = [], ""
    log = git("log", "--no-renames", "--diff-filter=D", "--name-only", "--format=@%H", "--",
              pathspec)  # fmt: skip
    for line in log.splitlines():
        if line.startswith("@"):
            commit = line[1:]
        elif line:
            out.append((f"{commit}^", line))
    return out


def blobs(wanted: list[tuple[str, str]]) -> dict[tuple[str, str], str]:
    """The text of each `(commit, path)` that is there, by one `git cat-file --batch`."""
    asked = "".join(f"{commit}:{path}\n" for commit, path in wanted).encode()
    out = subprocess.run(["git", "cat-file", "--batch"], input=asked, capture_output=True,
                         check=True).stdout  # fmt: skip
    texts, at = {}, 0
    for key in wanted:
        end = out.index(b"\n", at)
        head = out[at:end].split()
        at = end + 1
        if head[-1] == b"missing":
            continue
        size = int(head[-1])
        texts[key] = out[at : at + size].decode("utf-8", "replace")
        at += size + 1
    return texts


def refused(module, root: Path, rel: str, record: str, texts: tuple[str, str], role: str):
    """Each problem `module` finds in the reply at `rel`, filed with the record at `record`,
    `texts` the record's and the reply's."""
    for path, held in ((root / record, texts[0]), (root / rel, texts[1])):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(held, encoding="utf-8", newline="\n")
    return module.evidence_problems(root, root, root / rel, role)


def starts(command: str, calls: list[dict], key) -> str | None:
    """The call that `command` starts or follows a separator in, ending where a command does."""
    held = re.sub(r"^\s*(?:! )?\s*cd\s+[^&;|\n]+?\s*(?:&&|;|\n)\s*", "", command.removeprefix("! "))
    words = r"\s+".join(re.escape(w) for w in key(held).split())
    if not words:
        return None
    found = re.compile(rf"(?:^|[;&|\n(`])[ \t]*{words}\s*(?:2>&1\s*)?(?=$|[;&|\n)`]|#)")
    return next((c["command"] for c in calls if found.search(re.sub(r"\\+", r"\\", c["command"]))),
                None)  # fmt: skip


def as_cited(module, cited: str, calls: list[dict]) -> str:
    """Citation `cited` as its reply held it: the file joins its lines, so one that opens a heredoc
    is read again from the call that starts with its words, whose lines the record kept."""
    key = module._command_key(cited)
    held = (c["command"] for c in calls if module._command_key(c["command"]).startswith(key))
    return next(held, cited) if "<<" in cited else cited


def before_mend(text: str, mend: str) -> str:
    """A record's `text` with only the runs before the mend, or the reask, `mend` names."""
    task = "reask" if mend.endswith(" reask") else "mend"
    runs = re.split(r"(?m)^(?=## Run )", text)
    for i, run in enumerate(runs):
        if (m := re.search(r"(?m)^Task: (.*)$", run)) and m.group(1).endswith(task):
            return "".join(runs[:i])
    return text


def main() -> int:
    base = judge(git("show", f"{os.environ['SDLC_BASE']}:{JUDGE}"), "base_evidence")
    new = judge(Path(JUDGE).read_text(encoding="utf-8"), "new_evidence")
    pairs = []
    for commit, path in removed("*.evidence.md"):
        if m := RECORD.match(path):
            role = m["role"]
            rel = f"reviews/{m['stem']}/{role}.md" if role else f"build/{m['stem']}.md"
            pairs.append((commit, path, m["folder"], m["name"], rel, role or "builder"))
    texts = blobs([(c, p) for c, path, f, _, rel, _ in pairs for p in (path, f"{f}/{rel}")])
    counts = {"records": 0, "no reply": 0, "citations": 0, "both take": 0, "both refuse": 0}
    worse, false, better = [], [], []

    def shown(command: str) -> str:
        return new._shown(new._redacted(command))

    with tempfile.TemporaryDirectory() as scratch:
        for k, (commit, path, folder, name, rel, role) in enumerate(pairs):
            reply = texts.get((commit, f"{folder}/{rel}"))
            if reply is None:
                counts["no reply"] += 1
                continue
            counts["records"] += 1
            root = Path(scratch) / str(k) / name
            record = path.removeprefix(f"{folder}/")
            held = (texts[commit, path], reply)
            old, now = (refused(m, root, rel, record, held, role) for m in (base, new))
            place = new.factory
            read = place._placeholders(place._own_folder(reply, name), root)
            calls = new.read_evidence_record(texts[commit, path])
            longer = {shown(c): [shown(c), shown(more)] for c, more in base._cited(read) or []}
            for command in new.cited_commands(read) or []:
                counts["citations"] += 1
                at, text = f"{name} {rel}", shown(command)
                then = [p for p in old if any(p.startswith(f"{rel}: `{t}`: ")
                                              for t in longer.get(text, [text]))]  # fmt: skip
                here = [p for p in now if p.startswith(f"{rel}: `{text}`: ")]
                if here and not then:
                    worse.append(f"{at}: {here[0]}")
                elif then and not here:
                    better.append(
                        f"{at}: `{text}`\n    was: {then[0].partition(f'`{text}`')[2][:300]}"
                    )
                else:
                    counts["both refuse" if here else "both take"] += 1
                never = any(new.CITED_NEVER_RAN in p for p in here)
                if never and (ran := starts(command, calls, new._command_key)):
                    false.append(f"{at}: `{text}` ran in `{shown(ran)}`")
        print(f"# Taken only by this judge: {len(better)}")
        print("\n".join(better))
        lines = removed("*/runs/never-ran.jsonl")
        told = blobs(lines)
        print("\n# Each recorded never-ran citation, on the runs before its mend")
        for k, (commit, path) in enumerate(lines):
            folder, name = path.rsplit("/", 2)[0], path.split("/")[-3]
            for line in told[commit, path].splitlines():
                row = json.loads(line)
                stem = re.sub(r"^reviews/([^/]+)/(.*)\.md$", r"build/\1.\2", row["reply"])
                record = f"{stem.removesuffix('.md')}.evidence.md"
                text = blobs([(commit, f"{folder}/{record}")]).get((commit, f"{folder}/{record}"))
                role = "behaviour" if row["reply"].endswith("behaviour.md") else "builder"
                root = Path(scratch) / f"never-{k}" / name
                ran = before_mend(text or "", row["mend"])
                cited = as_cited(new, row["cited"], new.read_evidence_record(ran))
                held = (ran, f"## Evidence\n\n$ {cited}\n")
                found = refused(new, root, row["reply"], record, held, role)
                verdict = "still refused" if found else "passes"
                print(f"{verdict}: {name} {row['mend']} ({row['shape']}): `{row['cited'][:300]}`")
    print(f"\n# Taken by the base's judge and refused by this one: {len(worse)}")
    print("\n".join(worse))
    print(f"\n# Refused as never ran, though a call ran it: {len(false)}")
    print("\n".join(false))
    print("\n" + ", ".join(f"{v} {k}" for k, v in counts.items()))
    return 1 if worse or false or not counts["records"] else 0


if __name__ == "__main__":
    sys.exit(main())
