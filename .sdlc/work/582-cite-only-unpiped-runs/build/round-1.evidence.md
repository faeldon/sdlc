# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: eb939509-d6f8-4fed-941b-f422abe4ac19
Task: build

### Call 1

Command:
    ls .sdlc/work/582-cite-only-unpiped-runs/ && cat .sdlc/work/582-cite-only-unpiped-runs/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      `**End it with `## Evidence`:**` paragraph's middle: keep "cite each command your claims rest on,
      as `$ <command>`, and cite a green run" and the record's fact (exit and last `EVIDENCE_TAIL`
      lines), then say: cite a command only if its last run was unpiped and stood on its own (not
      before a `;`); before citing one you ran through a pipe, run it again unpiped and cite that run.
      Keep the negated-citation sentence.
    - Update `CITES_GREEN` in `tests/test_evidence_record.py` to the new paragraph and its docstring
      (573's line), so `test_the_evidence_prompts_ask_for_citations` pins it in both prompts; the
      `EVIDENCE_TAIL` assertion stays.
    - Leave `evidence.py`'s refusal words, the mend prompt and the behaviour reviewer's prose evidence
      as they are.
    - Check: `uv run --group dev pytest -q tests/test_evidence_record.py`, `./check.sh`.

    ## Open questions

    - Should the paragraph still mention `set -o pipefail` as a way to cite a piped run? Recommended:
      no; one instruction is easier to follow, and the refusal's own words still name it.
    ?? .sdlc/work/582-cite-only-unpiped-runs/
    e70f484a File 2026-12-26-9
    65452162 File 2026-12-26-5, 2026-12-26-6, 2026-12-26-7, 2026-12-26-8
    82ad3385 Close 555-factory-lands-through-prs

### Call 2

Command:
    grep -n -A14 'End it with' plugins/factory/agents/builder.md plugins/factory/agents/resolver.md; grep -n -B3 -A30 'CITES_GREEN' tests/test_evidence_record.py
Exit: 0
Output:
    880-@pytest.mark.portable
    881-def test_a_call_splits_into_its_parts() -> None:
    882-    """249: a call's parts are its pipeline stages and chained commands, split at an unquoted
    883-    `|`, `;`, `&&`, `||` or newline, each with the separator before it; a quoted or escaped
    884-    separator, or a call the script can't split safely, is no split."""
    885-    parts = factory.evidence.command_parts
    886-    assert parts("grep -n 'a|b' f.py | head -30") == [("", "grep -n 'a|b' f.py"), ("|", "head -30")]
    887-    assert parts('grep -n "a\\|b" f.py') == [("", 'grep -n "a\\|b" f.py')]
    888-    assert parts("grep a\\|b f") == [("", "grep a\\|b f")]
    889-    assert parts("ruff check a && ruff format --check a || true; git status") == [
    890-        ("", "ruff check a"), ("&&", "ruff format --check a"), ("||", "true"), (";", "git status")
    891-    ]  # fmt: skip
    892-    assert parts("cd x\npytest 2>&1 | tail -4") == [
    893-        ("", "cd x"), (";", "pytest 2>&1"), ("|", "tail -4")
    894-    ]  # fmt: skip
    895-    for whole in ("echo 'open | x", "a $(b | c)", "a `b | c`", "(a | b)", "cat <<EOF | x",
    896-                  "a & b", "a |& b"):  # fmt: skip
    897-        assert parts(whole) == [("", whole)], whole
    898-    assert parts("a | b # c | d") == [("", "a"), ("|", "b")], "a comment is no split"
    899-

### Call 3

Command:
    grep -n 'CITED_PART_RUN' -A6 plugins/factory/scripts/evidence.py | head -60
Exit: 0
Output:
    1044:CITED_PART_RUN = "it ran only as part of"
    1045-CITED_RED_RUN = "its last run exited"
    1046-CITED_REFUSED = "the harness refused every run of it before it started"
    1047-# A plain citation of a call a hook refused whole (402, `_hook_refused()`).
    1048-CITED_HOOK_REFUSED = "a hook refused its last run before it started"
    1049-# A never-ran citation inside a call the script can't read (473, `_unread_run()`): said after
    1050-# `CITED_NEVER_RAN`'s words, so its mend's cause stays `never-run`, with the reason.
    --
    1322:        return (f"{CITED_PART_RUN} `{shown}`, whose exit is its pipe's last stage's: run it "
    1323-                "unpiped, or after `set -o pipefail`")  # fmt: skip
    1324-    # `&&` tells a part's exit only when it is 0, which `!` refuses (300).
    1325-    join = "" if text.startswith(NEGATED) else ", or join it with `&&`"
    1326:    return (f"{CITED_PART_RUN} `{shown}`, whose exit doesn't tell for it: run it on its "
    1327-            f"own{join}")  # fmt: skip
    1328-
    1329-
    1330-def _judged(root: Path, folder: Path, reply: Path, role: str) -> list[dict]:
    1331-    """What's wrong with the evidence of the reply at `reply`, by `role` (244 R7): the one judge,
    1332-    one `{"text", "never_ran"}` a problem, `never_ran` None but for a citation refused as never

### Call 4

Command:
    git grep -n 'adds nothing to your evidence\|adds nothing to' -- . ':!.sdlc/work' | head; git grep -n 'pipefail' -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    plugins/factory/agents/builder.md:335:and the last 20 lines of its output, so a `| tail` or `| head` adds nothing to your evidence and
    plugins/factory/agents/resolver.md:74:and the last 20 lines of its output, so a `| tail` or `| head` adds nothing to your evidence and
    tests/test_evidence_record.py:846:    "command's exit and the last 20 lines of its output, so a `| tail` or `| head` adds nothing to "
    plugins/factory/README.md:821:  The rules (whose exit a chain tells, `set -o pipefail`, a `! ` citation, a run the harness refused

### Call 5

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 1
Output:
        @pytest.mark.portable
        def test_the_evidence_prompts_ask_for_citations() -> None:
            """R12, 550 R15, 563: the builder and the resolver are asked to cite each command their claims
            rest on, a green run of it, and told no more of how to word one: the script matches a citation
            by what ran. The behaviour check is asked for prose, with no citation syntax: its
            record alone is judged. 573: they are told the record keeps each command's exit and its
            output's last `EVIDENCE_TAIL` lines. 582: as they write the citations, they are asked to cite
            a command only if its last run was unpiped, and to rerun one that wasn't before citing it."""
            assert f"the last {factory.evidence.EVIDENCE_TAIL} lines of its output" in CITES_GREEN
            for name in ("builder.md", "resolver.md"):
                text = " ".join((AGENTS / name).read_text(encoding="utf-8").split())
    >           assert CITES_GREEN in text, name
    E           AssertionError: builder.md
    E           assert '**End it with `## Evidence`:** cite each command your claims rest on, as `$ <command>`, and cite a green run. The scr...ed and cite that run. A check whose success is a non-zero exit is cited negated: `! git grep -n "<ol

    tests/test_evidence_record.py:871: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
    1 failed in 0.72s

### Call 6

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.05s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations 2>&1 | grep -E 'AssertionError|passed|failed'
Exit: 0
Output:
    E           AssertionError: resolver.md
    tests/test_evidence_record.py:871: AssertionError
    1 failed in 0.08s

### Call 8

Command:
    git diff --stat && ! git grep -n 'adds nothing to your evidence' -- plugins tests docs README.md && uv run --group dev pytest -q tests/test_evidence_record.py
Exit: 0
Output:
     plugins/factory/agents/builder.md  |  9 +++++----
     plugins/factory/agents/resolver.md |  9 +++++----
     tests/test_evidence_record.py      | 16 +++++++++-------
     3 files changed, 19 insertions(+), 15 deletions(-)
    ........................................................................ [ 61%]
    ..............................................                           [100%]
    118 passed in 18.10s

### Call 9

Command:
    sed -n 815,826p plugins/factory/README.md
Exit: 0
Output:
      its mend names each one. A behaviour check has a record too, and is judged by it alone: its
      `## Evidence` says in prose what it ran and what it showed, which the script never parses, and it
      stops only when its record's latest run holds no command that started and gave an exit; its
      failing command is its finding. A citation is matched by what ran, not by how it is worded: by
      a call that is that command or holds it as one or more of its commands, whatever folder a `cd`
      before it names.
      The rules (whose exit a chain tells, `set -o pipefail`, a `! ` citation, a run the harness refused
      before it started, a record never written) are `scripts/evidence.py`'s docstring.
      A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
      that tool instead: each agent that runs commands lists both, the check reads both alike, and
      close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
      decision that follows prose is read where it stands (`opening()`). A reply

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 582
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/582-cite-only-unpiped-runs/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

