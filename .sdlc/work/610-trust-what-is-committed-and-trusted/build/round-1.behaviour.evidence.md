# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 455a6f18-0ac8-4c58-866b-4178330a975a
Task: review

### Call 1

Command:
    cd .sdlc/work/610-trust-what-is-committed-and-trusted && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat checks.md 2>/dev/null; ls build; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 82d109e9cf0fc47187206644b9f7e3acbc1eac63
    Changed: ecc84839ce3de66f0bf2da4cdad459fb0c615fa137c2669aa8248f53bcfd8d5c
    Build: 9a592088189634d6
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 494.9s, ended 2026-12-26T13:18:32Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    # Decisions

    - [ ] D1 (builder round 1, finding): Nit 2026-12-26-31 was already done by 590's patch round (R1), test included, so this change builds nothing for it.
    - [ ] D2 (builder round 1, finding): `_post_once()`'s `there()` skip is reachable and stays; `test_a_stopped_verdict_posts_once` shows it. The change's title says it goes.
    - [ ] D3 (builder round 1, finding): `there()` in `post_verdict()` and `post_notes()` matches any earlier verdict or notes, not the one being posted, so a stopped re-triage of an issue that already has a verdict can lose the new verdict. Le

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/610-trust-what-is-committed-and-trusted && git log --oneline -5 && git diff $(git merge-base HEAD main) --stat | tail -15; cat .sdlc/work/610-trust-what-is-committed-and-trusted/notes.md | head -40; cat .sdlc/work/610-trust-what-is-committed-and-trusted/build/round-1.md | head -40
Exit: 0
Output:
    **Docs:** `docs/REFERENCE.md` and `plugins/factory/README.md` both describe the landing's scan; each now says it reads the committed text (a symlink's target as git stores it) and the working tree's.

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

### Call 3

Command:
    uv run --group dev pytest -q -n 1 tests/test_train.py -k "leak_scan_reads_what or pushed_file_list_git or term_in_a_pushed_file" 2>&1 | tail -5; uv run --group dev pytest -q -n 1 tests/test_register_github.py tests/test_archive.py -k "member_s_comment_alone or stopped_verdict_posts_once" 2>&1 | tail -4; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/train.py
Exit: 0
Output:
    +        found += [f"{rel}:{n}" for n in sorted(hits)]
         return found


    +def _pushed_texts(root: Path, rel: str) -> list[str]:
    +    """Path `rel`'s text in checkout `root` as `HEAD` commits it and as the working tree holds
    +    it, each that is there and UTF-8 (610)."""
    +    texts = []
    +    with suppress(UnicodeDecodeError):
    +        code, out = factory._git_call(root, ("cat-file", "blob", f"HEAD:{rel}"), "text")
    +        if code == 0:
    +            texts.append(out)
    +    with suppress(OSError, UnicodeDecodeError):
    +        texts.append((root / rel).read_text(encoding="utf-8"))
    +    return texts
    +
    +
     def _reuse_gate(tree: Path, name: str, stacked: str, found: dict) -> str | None:
         """Append a reused PASS to change `name`'s landing gate record, on its stacked commit, naming
         the round attempt it stands on (484 R3), vouched before it is written, as `_reuse_build()`

