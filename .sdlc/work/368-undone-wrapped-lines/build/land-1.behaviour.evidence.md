# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 301bc9eb-3ee3-4068-b451-988c17aced22
Task: land-review

### Call 1

Command:
    ls .sdlc/work/368-undone-wrapped-lines .sdlc/work/368-undone-wrapped-lines/build .sdlc/work/368-undone-wrapped-lines/reviews/* && git diff --stat 7f65085d5214e834c016d628ab6435650fcd03ba...HEAD; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
     .../368-undone-wrapped-lines/runs/arbiter.sessions |   1 +
     .../368-undone-wrapped-lines/runs/builder.sessions |   1 +
     .../work/368-undone-wrapped-lines/runs/costs.jsonl |  15 +
     .../368-undone-wrapped-lines/runs/land-step.md     |   6 +
     .../368-undone-wrapped-lines/runs/land-times.jsonl |   1 +
     .../runs/machine-use.jsonl                         |  18 +
     .../runs/machine-waits.jsonl                       |   6 +
     .../work/368-undone-wrapped-lines/runs/mend-causes |   1 +
     .sdlc/work/368-undone-wrapped-lines/runs/mended    |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .sdlc/work/368-undone-wrapped-lines/runs/step.md   |   6 +
     plugins/factory/agents/approver.md                 |   6 +-
     plugins/factory/scripts/landing.py                 |  70 ++-
     tests/test_land.py                                 | 104 ++++
     45 files changed, 1850 insertions(+), 26 deletions(-)
    SDLC_CPUS=1

### Call 2

Command:
    W=.sdlc/work/368-undone-wrapped-lines; cat $W/intent.md $W/checks.md $W/decision.md $W/findings.md $W/build/land-1.gate.md | head -300; cat $W/reviews/round-2/behaviour.md; git diff 7f65085d5214e834c016d628ab6435650fcd03ba...HEAD -- plugins tests
Exit: 0
Output:
    +    tree = _ready(root, "noted", "noted's one")
    +    folder = _folder(tree)
    +    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {WRAP_NOTE}\n", encoding="utf-8")
    +    decision = folder / "decision.md"
    +    decision.write_text(
    +        decision.read_text(encoding="utf-8")
    +        + "\n- UNDONE: Rename the flag to what the docs call it,\n"
    +        "  once the docs settle on a name\n"
    +        "  → dropped: the flag went away in round 2\n",
    +        encoding="utf-8",
    +    )
    +    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
    +    [entry] = batch["batch"]
    +    assert entry["undone"][0].get("dropped") == "the flag went away in round 2", entry["undone"]
    +    assert "seed" not in entry["undone"][0], entry["undone"]
    +
    +
     @needs_uv
     def test_a_landing_files_each_approved_bug_once(tmp_path, capsys) -> None:
         """114 R18: land-check checks a bug's severity against the process doc's words, its paths and

### Call 3

Command:
    git grep -n "UNDONE\|def note_items\|def unwrapped\|read_proposals\|read_recover" -- plugins scripts | grep -v '\.md:'; grep -n "def note_items" -A40 plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py; grep -n "def unwrapped" -A14 plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py-562-    with what the question shows of it), its assumed decisions (the open defaults, each with what
    plugins/factory/scripts/landing.py-563-    the build assumed, its first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None
    plugins/factory/scripts/landing.py-564-    when it has none), the defaults the approver settled, each with its reason, never among those
    plugins/factory/scripts/landing.py-565-    to confirm, the `How to recover:` lines its commit will carry, and, read from its worktree
    plugins/factory/scripts/landing.py-566-    `root` with `cfg`, the agents' nits to file as `[nit]` entries (`nit_findings()`'s `file`,
    2967:def unwrapped(line: str) -> str:
    2968-    """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it
    2969-    kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
    2970-    m = WRAPPED_RE.match(line)
    2971-    if not m:
    2972-        return line
    2973-    return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))
    2974-
    2975-
    2976-def approver_weighing(
    2977-    folder: Path,
    2978-) -> tuple[list[tuple[str, str]], dict[str, dict], dict[str, str]]:
    2979-    """What the current `decision.md` says of the open defaults, never an archived one: each
    2980-    `- SETTLED: D<n>: <reason>` as (id, reason) in its order, each `- ESCALATED: D<n>: <why>`
    2981-    by id, the first of each, with the `sub_lines()` under it, as {"why", "options", "chose"}, and

### Call 4

Command:
    sed -n 555,640p plugins/factory/scripts/landing.py; grep -n "undone" plugins/factory/scripts/landing.py | head -40
Exit: 0
Output:
    806:    "settled", "resolved", "fixed", "kept", "unreviewed", "auto_off", "undone", "checks",
    1061:    undone = parts["undone"]
    1062:    if any("bug" in u for u in undone):
    1067:            excluded += [f"{why}: ship it by hand" for why in bad_bugs(undone, words)]
    1114:    if n := len((pre.get("undone") or {}).get("items") or []):
    1115:        add("undone", f"undone notes to dispose of: {n}")
    1212:    undone = any(c["undone"] for c in batch)
    1214:    bugs = any("bug" in u for c in batch for u in c["undone"])
    1215:    notes = ("its undone notes carried, filed as bugs or dropped" if bugs
    1216:             else "its undone notes carried or dropped")  # fmt: skip
    1217:    if undone and assumed:
    1219:    elif undone:
    1831:    """What the person's yes approved for change `folder`'s undone notes, its agents' nits and its
    1844:    seeds = [u for u in parts["undone"] if "seed" in u or "bug" in u]
    1867:                f"\n\n## [{entry_id}] [idea] {item['seed']}\n\nLeft undone by {folder.name}, "
    1880:    if parts["undone"]:
    1883:        for item in parts["undone"]:
    2011:        # Autopilot's yes approved the run, so it disposes as the person's yes does: each undone
    2811:    change is live: an ejection, the person's choice, is never undone."""
    4329:            f"its rebase conflicted a second time and was undone: /sdlc:ship {num} by hand brings "

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or preexisting_item_as_a_bug or recover or files_each_approved_bug_once"
Exit: 0
Output:
    ................                                                         [100%]
    16 passed, 227 deselected in 12.12s

