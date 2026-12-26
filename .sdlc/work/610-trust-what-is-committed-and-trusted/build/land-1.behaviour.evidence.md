# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 36613431-d088-4208-a8a8-27ce6c46026c
Task: land-review

### Call 1

Command:
    ls .sdlc/work/610-*/ .sdlc/work/610-*/build 2>&1 | head -30; cat .sdlc/work/610-*/intent.md | head -80; git diff --stat 22d689a79c6eb463eb1090a40bd4da94e6e62980...HEAD | tail -20
Exit: 0
Stages: 0 0
Output:
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  60 ++
     .../runs/machine-waits.jsonl                       |   2 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   5 +
     .../runs/step.md                                   |   6 +
     docs/REFERENCE.md                                  |   3 +-
     plugins/factory/README.md                          |   3 +-
     plugins/factory/scripts/train.py                   |  45 +-
     tests/test_register_github.py                      |  21 +
     tests/test_train.py                                |  27 +
     39 files changed, 1547 insertions(+), 17 deletions(-)

### Call 2

Command:
    git diff 22d689a79c6eb463eb1090a40bd4da94e6e62980...HEAD -- plugins/factory/scripts/train.py scripts tests docs plugins/factory/README.md; head -20 .sdlc/work/610-*/build/land-1.gate.md; cat .sdlc/work/610-*/build/round-1.md | head -40; ls .sdlc/work/610-*/checks.md
Exit: 1
Output:
    **`plan.md`:** written, since the Approach names three files. It records that `sdlc.py` and `register_github.py` need no edit.

    **`notes.md`:** one item left open. `there()` matches too much. In `post_verdict()` it is any verdict on the issue, and in `post_notes()` any notes for the entry. So if a run stops before a new verdict is posted, on an issue that already ha

    - FINDING: Nit 2026-12-26-31 was already done by 590's patch round (R1), test included, so this change builds nothing for it.
    - FINDING: `_post_once()`'s `there()` skip is reachable and stays; `test_a_stopped_verdict_posts_once` shows it. The change's title says it goes.
    - FINDING: `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes, not the one being posted, so a stopped re-triage of an issue that already has a verdict can lose the new verdict. Left in `notes.md`.
    - UNTESTABLE: none

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_train.py -k "leak_scan_reads_what or pushed_file_list_git or term_in_a_pushed_file"
    $ uv run --group dev pytest -q tests/test_archive.py tests/test_register_github.py -k "test_a_drop_s_reason_is_read_from_a_member_s_comment_alone or stopped_verdict_posts_once"
    $ uv run --group dev pytest -q tests/test_modules.py
    $ uv run --group dev ruff check plugins/factory/scripts/train.py tests/test_train.py tests/test_register_github.py
    $ git grep -n -i "terms.local" -- README.md docs plugins/factory/README.md
    $ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 610
    (eval):1: no matches found: .sdlc/work/610-*/checks.md

### Call 3

Command:
    head -15 .sdlc/work/610-*/build/land-1.gate.md; uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "leak_scan_reads_what or term_in_a_pushed_file or pushed_file_list" 2>&1 | tail -5; uv run --group dev pytest -q tests/test_register_github.py -k stopped_verdict 2>&1 | tail -3; sed -n 1690,1760p plugins/factory/scripts/train.py
Exit: 0
Output:
    def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
        """Append a reused PASS to change `name`'s landing gate record, on its stacked commit, naming
        the round attempt it stands on (484 R3), vouched before it is written, as `_reuse_build()`
        writes one; `Exit: reused` and no `Seconds:`, since nothing ran. Why it couldn't, or None."""
        folder = tree / factory.work_rel(tree) / name
        path = factory.land_gate_path(folder, factory.land_round(folder) or 1)
        attempt = len((factory.read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        section = (
            f"## Attempt {attempt}\n\nVerdict: PASS\nCommand: {found['command']}\n"
            f"Reused: {found['from']} attempt {found['attempt']}, tree {found['tree'][:16]}\n"
            f"Build: {stacked[:16]}\nExit: reused\nTree: unchanged\n\n"
            f"Last {factory.GATE_TAIL} lines of its output:\n\n"
            f"    gate: reused from {found['from']}: the tree that lands is the tree it passed, but "
            "for the register and the change's own folder\n"
        )
        earlier = path.read_text(encoding="utf-8").partition("\n")[2] if path.is_file() else ""
        earlier = earlier.rstrip("\n") + "\n" if earlier.strip() else ""
        text = f"GATE: PASS\n{earlier}\n{section}"
        try:

